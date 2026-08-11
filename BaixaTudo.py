from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from PersonalizadosAll import  InputDater, Dropdown, Text, validaCEP, PreencheLogo
# from Awaiter import wait_file, zerobreaker
import os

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
    logomarca=''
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
    options.add_argument("--unsafely-treat-insecure-origin-as-secure=http://associadovp.laks.net.br")  # Replace example.com with your site's domain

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

    link = 'https://associadovp.laks.net.br/'


    # Acesso = os.getenv('Acesso') or "adm.curitiba@viapermuta.com.br"
    # Unidade = os.getenv('Unidade') or "Curitiba"


    navegador.get(link)
    campo_login = WebDriverWait(navegador, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-original-name="usu_login"]'))
    )
    campo_login.send_keys(Acesso)
    sleep(1)
    #  navegador.find_element(By.NAME, "usu_senha").send_keys("123456")
    navegador.find_element(By.CSS_SELECTOR, 'input[data-original-name="usu_senha"]').send_keys("123456")
    sleep(1)
    navegador.find_element(By.CLASS_NAME, "btn-warning").click()

    # Espera até que um elemento indicando que o login foi bem-sucedido esteja visível
    WebDriverWait(navegador, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "card-category")))
    # quit()
    navegador.get("https://associadovp.laks.net.br/franquia/cadastro-associados")

    #WebDriverWait(navegador, 10).until(EC.presence_of_element_located((By.XPATH, "//button[text()=' Exportar extrato do associado']")))
    WebDriverWait(navegador, 100).until(EC.invisibility_of_element_located((By.CLASS_NAME, "loading-backdrop"))); sleep(0.5)

    # Clicka no Botão de Cadastrar..
    button_cadastrar_associado = navegador.find_element(By.XPATH, "//button[text()='cadastrar associado']")
    button_cadastrar_associado.click(); sleep(0.5)
    
    # Text(navegador=navegador, label="Descritivo do Associado", text=os.path.abspath("tmp.png"), longtext="textarea"); sleep(0.5)
    
    # Define Número:
    Text(navegador=navegador, label="Número", text=numero); sleep(0.5)

    # Define Complemento:
    Text(navegador=navegador, label="Complemento", text=complemento); sleep(0.5)
    
    # Preenche Campos:
    if(logomarca):
        try:
            PreencheLogo(navegador, logomarca)
        except Exception as e:
            with open("erros.log", "a") as arquivo:
                arquivo.write(f"Ocorreu um erro: {str(e)}\n")

    # Preenche Campos:

    # Define cpf_ou_cnpj:
    Text(navegador=navegador, label="CPF ou CNPJ", text=cpf_ou_cnpj); sleep(0.5)

    # Define Razão Social:
    Text(navegador=navegador, label="Razão Social", text=razao_social); sleep(0.5)

    # Define Nome Fantasia:
    Text(navegador=navegador, label="Nome Fantasia", text=nome_fantasia); sleep(0.5)

    # Define Cód. Associado:

    # Define Situação:
    # Dropdown(navegador=navegador, label="Situação", desiredOption="Ativo"); sleep(0.5)

    # Define Segmento:
    Dropdown(navegador=navegador, label="Segmento", desiredOption=segmento); sleep(0.5)

    # Define Descritivo do Associado
    Text(navegador=navegador, label="Descritivo do Associado", text=descritivo_do_associado, longtext="textarea"); sleep(0.5)
    # Text(navegador=navegador, label="Descritivo do Associado", text=os.path.abspath("tmp.png"), longtext="textarea"); sleep(0.5)

    # Define Produtos do Associado
    Text(navegador=navegador, label="Produtos do Associado", text=produtos_do_associado or 'produtos', longtext="textarea"); sleep(0.5)

    # Define Contato Gestor:
    Text(navegador=navegador, label="Contato Gestor", text=contato_gestor); sleep(0.5)

    # Define Email Gestor:
    Text(navegador=navegador, label="Email Gestor", text=email_gestor); sleep(0.5)

    # Define Telefone Gestor:
    Text(navegador=navegador, label="Telefone Gestor", text=telefone_gestor); sleep(0.5)

    # # Define Telefone Gestor:
    # Text(navegador=navegador, label="Telefone Gestor", text=telefone_gestor); sleep(0.5)

    # comissao_compra_percentual=2.5,
    # comissao_compra_valor=150.00,
    # comissao_venda_percentual=5.0,
    # comissao_venda_valor=300.00,


    ### ENDEREÇO: ###
    # Define CEP:
    Text(navegador=navegador, label="CEP", text=cep); sleep(5)
    
    if not validaCEP(navegador):

        # Define Estado:
        Dropdown(navegador=navegador, label="Estado", desiredOption=estado); sleep(0.5); sleep(0.5)

        # Define Cidade:
        Dropdown(navegador=navegador, label="Cidade", desiredOption=cidade); sleep(0.5); sleep(0.5)

        # Define Logradouro:
        Text(navegador=navegador, label="Logradouro", text=logradouro); sleep(0.5)

        # Define Bairro:
        Text(navegador=navegador, label="Bairro", text=bairro); sleep(0.5)

    # Verificação extra: mesmo quando o CEP é válido, o autopreenchimento pode
    # deixar algum campo de endereço em branco. Lê cada campo e, se estiver
    # faltando, preenche com o respectivo dado recebido no parâmetro da função.

    # Estado (dropdown):
    estado_atual = navegador.find_element(By.XPATH, "//label[contains(text(), 'Estado')]") \
        .find_element(By.XPATH, "./following-sibling::div[contains(@class, 'react-select-container')]").text
    if estado and estado_atual.strip() in ('', 'Selecione'):
        Dropdown(navegador=navegador, label="Estado", desiredOption=estado); sleep(0.5)

    # Cidade (dropdown):
    cidade_atual = navegador.find_element(By.XPATH, "//label[contains(text(), 'Cidade')]") \
        .find_element(By.XPATH, "./following-sibling::div[contains(@class, 'react-select-container')]").text
    if cidade and cidade_atual.strip() in ('', 'Selecione'):
        Dropdown(navegador=navegador, label="Cidade", desiredOption=cidade); sleep(0.5)

    # Logradouro (input de texto):
    logradouro_atual = navegador.find_element(By.XPATH, "//label[contains(text(), 'Logradouro')]") \
        .find_element(By.XPATH, "./following-sibling::input").get_attribute("value")
    if logradouro and not (logradouro_atual or "").strip():
        Text(navegador=navegador, label="Logradouro", text=logradouro); sleep(0.5)

    # Bairro (input de texto):
    bairro_atual = navegador.find_element(By.XPATH, "//label[contains(text(), 'Bairro')]") \
        .find_element(By.XPATH, "./following-sibling::input").get_attribute("value")
    if bairro and not (bairro_atual or "").strip():
        Text(navegador=navegador, label="Bairro", text=bairro); sleep(0.5)

    # # Define Número:
    # Text(navegador=navegador, label="Número", text=numero); sleep(0.5)

    # # Define Complemento:
    # Text(navegador=navegador, label="Complemento", text=complemento); sleep(0.5)

    ## ENCERRAMENTO: clica em Salvar e captura a mensagem (toast) que o site retorna.
    # O texto do toast (ex.: "Dados inseridos." ou "O CNPJ/CPF já existe na base,
    # favor alterar.") é a única fonte confiável de sucesso/erro - o HTTP 200 do
    # Flask sozinho não diz se o cadastro foi aceito.
    mensagem = ""
    try:
        try:
            botao_salvar = WebDriverWait(navegador, 15).until(
                EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Salvar']"))
            )
            botao_salvar.click()
            resultado = WebDriverWait(navegador, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-notify='container']"))
            )
            mensagem = resultado.text.strip()

        except Exception:
            # Fallback: se o toast não apareceu, tenta fechar o modal, reabrir o
            # formulário e salvar de novo, capturando a mensagem que vier.
            fechar_modal = WebDriverWait(navegador, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#ModalFormAssociado button[data-dismiss='modal']"))
            )
            fechar_modal.click(); sleep(2)
            WebDriverWait(navegador, 100).until(EC.invisibility_of_element_located((By.CLASS_NAME, "loading-backdrop"))); sleep(0.5)
            navegador.find_element(By.XPATH, "//button[text()='cadastrar associado']").click(); sleep(1)
            navegador.find_element(By.XPATH, "//button[text()=' Salvar']").click()
            resultado = WebDriverWait(navegador, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-notify='container']"))
            )
            mensagem = resultado.text.strip()
    finally:
        sleep(2)
        navegador.quit()
        sleep(1)

    # Classifica a partir da mensagem do site. Só é sucesso se o toast confirmar
    # a inserção; qualquer outra coisa (CNPJ duplicado, campo obrigatório, etc.)
    # é tratada como falha e a mensagem volta para o webhook.
    sucesso = any(p in mensagem.lower() for p in ("dados inseridos", "sucesso", "inserid"))
    print(f"[BaixaTudo] sucesso={sucesso} | mensagem={mensagem!r}", flush=True)

    return {"sucesso": sucesso, "mensagem": mensagem or "Nenhuma mensagem retornada pelo site."}


# CHAMADA:
# BaixaTudo()
