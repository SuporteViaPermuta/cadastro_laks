from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from PersonalizadosAll import PreencheLogo
from PersonalizadosVP import AbaVP, CampoVP, ValorCampoVP, SelectVP, ValorSelectVP, SalvarVP, CamposInvalidosVP
# from Awaiter import wait_file, zerobreaker
import os

# URL base do site LAKS. Pode ser sobrescrita pela variável de ambiente LAKS_URL
# (ex.: no override do systemd) sem mexer no código. As rotas internas
# (/franquia/cadastro-associados etc.) são as mesmas em todos os ambientes.
LAKS_URL = os.getenv("LAKS_URL", "https://associadovp.laks.net.br/").rstrip("/") + "/"

def BaixaTudo(
    Acesso='',
    Unidade='',
    cpf_ou_cnpj='',
    razao_social='',
    nome_fantasia='',
    cod_associado='',
    situacao='',
    segmento='',
    descritivo_do_associado='',
    produtos_do_associado='',
    contato_gestor='',
    email_gestor='',
    telefone_gestor='',
    comissao_compra_percentual='',
    comissao_compra_valor='',
    comissao_venda_percentual='',
    comissao_venda_valor='',
    cep= '',
    estado='',
    cidade='',
    logradouro='',
    numero='',
    complemento='',
    bairro='',
    logomarca='',
    salvar=True
):
    
    # Days = os.getenv('Days') or 0
    # print(produtos_do_associado)

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")

    # Navegação anônima (sem pop-ups do perfil)
    # options.add_argument("--incognito") 

    # Ignorarcertificados
    options.add_argument("--ignore-certificate-errors")

    # Desativa extensões e infobars
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")

    # Desativa plugins e outros recursos de mídia
    options.add_argument("--disable-plugins")
    options.add_argument("--disable-popup-blocking")

    # Desativa sandbox e uso intensivo de recursos (útil em ambientes com poucos recursos)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    options.add_argument("--disable-blink-features=AutomationControlled")  # Remove detecção de automação
    options.add_argument("--disable-popup-blocking")  # Desativa bloqueio de pop-ups
    options.add_argument("--allow-running-insecure-content")  # Allow insecure content
    options.add_argument(f"--unsafely-treat-insecure-origin-as-secure={LAKS_URL.rstrip('/')}")

    # Desabilita o carregamento de imagens
    prefs0 = {"profile.managed_default_content_settings.images": 2}

    prefs  = {
        # "profile.managed_default_content_settings.images": 2,
        "download.default_directory": f'{os.path.join(os.path.expanduser("~"), "Downloads")}',  # Define a pasta de downloads
        "download.prompt_for_download": False,  # Baixar sem perguntar
        "download.directory_upgrade": True,
        "safebrowsing.enabled": False,  # Desativa proteção contra arquivos inseguros
        "safebrowsing.disable_download_protection": True,
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False

    }
    options.add_experimental_option("prefs", prefs)
    # options.set_preference("permissions.default.image", 2)

    navegador = webdriver.Chrome(options=options)

    link = LAKS_URL


    # Acesso = os.getenv('Acesso') or "adm.curitiba@viapermuta.com.br"
    # Unidade = os.getenv('Unidade') or "Curitiba"


    ## LOGIN ##
    # O site ofusca o atributo "name" dos inputs (attr_0_xxxx), mas mantém o
    # data-original-name estável; por isso os seletores usam esse atributo.
    navegador.get(link)
    campo_login = WebDriverWait(navegador, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-original-name="usu_login"]'))
    )
    campo_login.send_keys(Acesso)
    sleep(1)
    navegador.find_element(By.CSS_SELECTOR, 'input[data-original-name="usu_senha"]').send_keys("123456")
    sleep(1)

    # Botão de entrar: layout novo (button.vp-auth__submit) com fallback para o
    # layout antigo (.btn-warning).
    botoes_entrar = navegador.find_elements(By.CSS_SELECTOR, "button.vp-auth__submit") \
        or navegador.find_elements(By.CLASS_NAME, "btn-warning")
    if not botoes_entrar:
        navegador.quit()
        return {"sucesso": False, "mensagem": "Botão de login não encontrado na página (layout do site mudou?)."}
    botoes_entrar[0].click()

    # Espera o login concluir: ou entra no painel (URL /dashboard ou .card-category)
    # ou o site mostra um alerta de erro (ex.: "Credenciais inválidas").
    def _login_resolvido(d):
        return "/dashboard" in d.current_url \
            or d.find_elements(By.CLASS_NAME, "card-category") \
            or d.find_elements(By.CSS_SELECTOR, ".vp-auth__alert--danger, .alert-danger")
    WebDriverWait(navegador, 20).until(_login_resolvido)
    alerta_login = navegador.find_elements(By.CSS_SELECTOR, ".vp-auth__alert--danger, .alert-danger")
    if alerta_login and "/dashboard" not in navegador.current_url:
        msg_login = alerta_login[0].text.strip()
        print(f"[BaixaTudo] falha no login em {link}: {msg_login!r}", flush=True)
        navegador.quit()
        return {"sucesso": False, "mensagem": f"Falha no login ({Acesso}): {msg_login}"}

    ## CADASTRO ##
    # Layout novo: o formulário é um diálogo com abas. Cada aba precisa estar
    # ativa para os campos dela existirem/serem visíveis.
    mensagem = ""
    sucesso = False
    quebrou = False
    campos_invalidos = []
    etapa = "abrir o formulário de cadastro"
    try:
        navegador.get(f"{link}franquia/cadastro-associados")
        botao_cadastrar = WebDriverWait(navegador, 60).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(normalize-space(.), 'Cadastrar associado')]"))
        )
        sleep(1)
        botao_cadastrar.click()
        WebDriverWait(navegador, 20).until(EC.presence_of_element_located((By.CSS_SELECTOR, "#ModalFormAssociadoId")))
        sleep(1)

        ### ABA: DADOS CADASTRAIS ###
        etapa = "aba Dados cadastrais"
        AbaVP(navegador, "Dados cadastrais")

        # Logomarca (opcional). Erro aqui não impede o cadastro.
        if logomarca:
            try:
                PreencheLogo(navegador, logomarca)
            except Exception as e:
                with open("erros.log", "a") as arquivo:
                    arquivo.write(f"Ocorreu um erro: {str(e)}\n")

        CampoVP(navegador, "emp_cpfcnpj", cpf_ou_cnpj, apenas_digitos=True)
        CampoVP(navegador, "emp_razaosocial", razao_social)
        CampoVP(navegador, "emp_nomefantasia", nome_fantasia)
        # Cód. associado: gerado automaticamente pelo site.
        # Situação: vem fixa em "Análise" (única opção, desabilitada) - não é preenchida.
        # Faturar / Autorizar divulgação: já vêm com padrão do site.
        SelectVP(navegador, "Segmento", segmento)
        CampoVP(navegador, "emp_descritivo", descritivo_do_associado)
        CampoVP(navegador, "emp_produto", produtos_do_associado or "produtos")

        ### ABA: GESTOR E CONTATO ###
        etapa = "aba Gestor e contato"
        AbaVP(navegador, "Gestor e contato")
        CampoVP(navegador, "emp_contatoadmin", contato_gestor)
        CampoVP(navegador, "emp_emailadmin", email_gestor)
        CampoVP(navegador, "emp_telefoneadmin", telefone_gestor, apenas_digitos=True)
        # comissao_compra_percentual / comissao_compra_valor /
        # comissao_venda_percentual / comissao_venda_valor: não preenchidos (como antes).

        ### ABA: ENDEREÇO ###
        etapa = "aba Endereço"
        AbaVP(navegador, "Endereço")
        CampoVP(navegador, "len_cep", cep, apenas_digitos=True)
        # Tira o foco do CEP para disparar a busca de endereço e espera o autopreenchimento.
        navegador.find_element(By.CSS_SELECTOR, "#ModalFormAssociadoId [name='len_complemento']").click()
        for _ in range(8):
            sleep(0.5)
            if ValorSelectVP(navegador, "Estado") or ValorCampoVP(navegador, "len_logradouro"):
                break
        sleep(1)

        # Verificação: o autopreenchimento pelo CEP costuma deixar Estado/Cidade
        # em "Selecione" (e às vezes Logradouro/Bairro vazios). Preenche só o que
        # estiver faltando com os dados recebidos nos parâmetros.
        SelectVP(navegador, "Estado", estado, so_se_vazio=True); sleep(0.5)
        SelectVP(navegador, "Cidade", cidade, so_se_vazio=True); sleep(0.5)
        CampoVP(navegador, "len_logradouro", logradouro, so_se_vazio=True)
        CampoVP(navegador, "len_bairro", bairro, so_se_vazio=True)
        CampoVP(navegador, "len_numero", numero)
        CampoVP(navegador, "len_complemento", complemento)

        ## ENCERRAMENTO: clica em Salvar e captura o toast que o site retorna.
        # O toast (.vp-toast--success "Dados inseridos." / .vp-toast--danger
        # "Já existe um associado cadastrado com esse CPF/CNPJ.") é a única fonte
        # confiável de sucesso/erro - o HTTP 200 do Flask sozinho não diz nada.
        if not salvar:
            # Modo simulação: preenche tudo, lê os campos de volta e NÃO salva.
            campos = {
                "cpf_ou_cnpj": ValorCampoVP(navegador, "emp_cpfcnpj"),
                "razao_social": ValorCampoVP(navegador, "emp_razaosocial"),
                "nome_fantasia": ValorCampoVP(navegador, "emp_nomefantasia"),
                "descritivo_do_associado": ValorCampoVP(navegador, "emp_descritivo"),
                "produtos_do_associado": ValorCampoVP(navegador, "emp_produto"),
                "contato_gestor": ValorCampoVP(navegador, "emp_contatoadmin"),
                "email_gestor": ValorCampoVP(navegador, "emp_emailadmin"),
                "telefone_gestor": ValorCampoVP(navegador, "emp_telefoneadmin"),
                "cep": ValorCampoVP(navegador, "len_cep"),
                "estado": ValorSelectVP(navegador, "Estado"),
                "cidade": ValorSelectVP(navegador, "Cidade"),
                "logradouro": ValorCampoVP(navegador, "len_logradouro"),
                "numero": ValorCampoVP(navegador, "len_numero"),
                "complemento": ValorCampoVP(navegador, "len_complemento"),
                "bairro": ValorCampoVP(navegador, "len_bairro"),
            }
            AbaVP(navegador, "Dados cadastrais")
            campos["situacao"] = ValorSelectVP(navegador, "Situação")
            campos["segmento"] = ValorSelectVP(navegador, "Segmento")
            print(f"[BaixaTudo] simulacao (sem salvar) em {link}: {campos}", flush=True)
            return {"sucesso": True, "mensagem": "Simulação: formulário preenchido, não foi salvo.", "campos": campos}

        etapa = "salvar"
        sucesso, mensagem = SalvarVP(navegador)
        if not sucesso:
            campos_invalidos = CamposInvalidosVP(navegador)
    except Exception as e:
        # Antes a exceção subia pro Flask e virava HTTP 500 em HTML, sem motivo. Agora volta o passo e o porquê.
        quebrou = True
        detalhe = (str(e).strip().splitlines() or [""])[0].replace("Message:", "").strip() or type(e).__name__
        mensagem = f"O robô parou em '{etapa}': {detalhe}"
        if etapa == "salvar":
            mensagem += " (o Salvar foi clicado: confira na LAKS se o cadastro entrou)"
    finally:
        sleep(1)
        navegador.quit()

    print(f"[BaixaTudo] sucesso={sucesso} | mensagem={mensagem!r} | etapa={etapa!r} | campos_invalidos={campos_invalidos}", flush=True)

    return {
        "sucesso": sucesso,
        "mensagem": mensagem or "Nenhuma mensagem retornada pelo site.",
        "quebrou": quebrou,
        "etapa": etapa,
        "campos_invalidos": campos_invalidos,
    }


# CHAMADA:
# BaixaTudo()
