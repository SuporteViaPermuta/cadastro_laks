"""
Helpers para o layout novo do site LAKS / Via Permuta (classes "vp-*").

O formulário de associado agora é um diálogo com abas (Dados cadastrais,
Gestor e contato, Endereço, VPMIX). Os inputs têm atributo `name` estável
(emp_cpfcnpj, len_cep, ...), os selects são react-select com prefixo `vp-rs`
e o resultado do salvar aparece num toast `.vp-toast--success` / `.vp-toast--danger`.
"""
import re
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

FORM = "#ModalFormAssociadoId"


def AbaVP(navegador, nome):
    """Ativa uma aba do formulário (os campos das abas inativas ficam ocultos)."""
    aba = navegador.find_element(By.XPATH, f"//button[@role='tab' and normalize-space()='{nome}']")
    if aba.get_attribute("aria-selected") != "true":
        aba.click()
        sleep(0.7)


def _campo(navegador, name):
    return navegador.find_element(By.CSS_SELECTOR, f"{FORM} [name='{name}']")


def ValorCampoVP(navegador, name):
    return (_campo(navegador, name).get_attribute("value") or "").strip()


def CampoVP(navegador, name, texto, so_se_vazio=False, apenas_digitos=False):
    """Digita `texto` no input identificado pelo atributo name.

    so_se_vazio: não mexe no campo se ele já tiver valor (ex.: preenchido pelo CEP).
    apenas_digitos: envia só os dígitos (campos com máscara, como CNPJ/telefone/CEP,
    formatam sozinhos e duplicam a pontuação se ela for enviada).
    """
    if texto is None or str(texto) == "":
        return
    campo = _campo(navegador, name)
    if so_se_vazio and (campo.get_attribute("value") or "").strip():
        return
    valor = re.sub(r"\D", "", str(texto)) if apenas_digitos else str(texto)
    navegador.execute_script("arguments[0].scrollIntoView({block:'center'});", campo)
    campo.send_keys(valor)
    sleep(0.5)


def _container_select(navegador, label):
    lab = navegador.find_element(By.XPATH, f"//label[starts-with(normalize-space(), '{label}')]")
    return lab.find_element(By.XPATH, "./following-sibling::div[contains(@class, 'vp-rs')]")


def ValorSelectVP(navegador, label):
    """Texto da opção selecionada no react-select; '' se estiver em 'Selecione'/vazio."""
    cont = _container_select(navegador, label)
    valores = cont.find_elements(By.CSS_SELECTOR, ".vp-rs__single-value")
    valor = valores[0].text.strip() if valores else ""
    return "" if valor in ("", "Selecione") else valor


def SelectVP(navegador, label, opcao, so_se_vazio=False):
    """Escolhe `opcao` (texto exato) no react-select que segue o label."""
    if opcao is None or str(opcao) == "":
        return
    if so_se_vazio and ValorSelectVP(navegador, label):
        return
    cont = _container_select(navegador, label)
    navegador.execute_script("arguments[0].scrollIntoView({block:'center'});", cont)
    cont.find_element(By.CSS_SELECTOR, ".vp-rs__control").click()
    xpath = f"//div[contains(@class, 'vp-rs__option') and normalize-space()='{opcao}']"
    try:
        item = WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, xpath)))
    except Exception:
        # motivo legível pra quem chamou (antes virava TimeoutException sem mensagem → HTTP 500)
        raise ValueError(f"a opção '{opcao}' não existe na lista '{label}' da LAKS")
    # O rodapé do diálogo (botões Voltar/Salvar) pode cobrir o menu; centraliza a
    # opção na tela antes de clicar e usa clique via JS como fallback.
    navegador.execute_script("arguments[0].scrollIntoView({block:'center'});", item)
    sleep(0.3)
    try:
        item.click()
    except Exception:
        navegador.execute_script("arguments[0].click();", item)
    sleep(0.5)


def SalvarVP(navegador, timeout=20):
    """Clica em Salvar e devolve (sucesso, mensagem) a partir do toast do site."""
    botao = WebDriverWait(navegador, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, f"button[form='{FORM[1:]}'][type='submit']"))
    )
    navegador.execute_script("arguments[0].scrollIntoView({block:'center'});", botao)
    botao.click()

    # O aviso do site (toast) aparece e some sozinho, e a tela se redesenha depois de salvar. Ler o texto e a
    # classe DENTRO da espera, de uma vez, e tratar elemento que sumiu no meio (stale) como \"ainda nao deu pra
    # ler\": antes, se o toast era redesenhado entre achar e ler, o robo quebrava com \"stale element reference\"
    # DEPOIS de ter clicado em Salvar, sem dizer se o cadastro tinha entrado (caso Puerta, 26/11/2026).
    def _toast_lido(d):
        for t in d.find_elements(By.CSS_SELECTOR, ".vp-toast"):
            try:
                if not t.is_displayed():
                    continue
                texto = t.text.strip()
                if texto:
                    return (texto, t.get_attribute("class") or "")
            except StaleElementReferenceException:
                continue
        return False

    mensagem, classe = WebDriverWait(navegador, timeout, ignored_exceptions=(StaleElementReferenceException,)).until(_toast_lido)
    sucesso = "vp-toast--success" in classe
    return sucesso, mensagem


def CamposInvalidosVP(navegador):
    """Depois de um Salvar recusado: campos que a LAKS marcou, com o aviso mostrado embaixo de cada um.

    Os campos de todas as abas ficam no DOM (os das abas inativas só ficam ocultos), então uma
    leitura só cobre o formulário inteiro. Usa textContent porque innerText ignora o que está oculto.
    """
    js = """
    const limpa = t => (t || '').replace(/\\s+/g, ' ').replace(/\\*/g, '').trim();
    const out = [];
    document.querySelectorAll('#ModalFormAssociadoId .vp-field__error').forEach(e => {
      const aviso = limpa(e.textContent); if (!aviso) return;
      let box = e.parentElement, lab = null, inp = null;
      for (let i = 0; i < 4 && box && !(lab || inp); i++) { lab = box.querySelector('label'); inp = box.querySelector('input,textarea'); if (!(lab || inp)) box = box.parentElement; }
      out.push({campo: limpa(lab ? lab.textContent : '') || (inp ? inp.name : ''), nome: inp ? inp.name : '', valor: inp ? inp.value : '', aviso});
    });
    return out;
    """
    try:
        return navegador.execute_script(js) or []
    except Exception:
        return []
