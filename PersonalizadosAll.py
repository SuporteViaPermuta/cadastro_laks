from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from time import sleep

def Dropdown(navegador, label, desiredOption, siblingClass="react-select-container", Letters_minAss=0, hidden=False, index=0, TLE=0):
    # Inicio:

    label_element = navegador.find_element(By.XPATH, f"//label[contains(text(), '{label}')]")

    if label_element and not hidden:
        react_element = label_element.find_element(By.XPATH, f"./following-sibling::div[contains(@class, '{siblingClass}')]")
    else:
        react_element = navegador.find_element(By.XPATH, f"//div[contains(@class, '{siblingClass}')]")
        
    # rola pro elemento:
    navegador.execute_script("arguments[0].scrollIntoView();", react_element)

    actions = ActionChains(navegador, 500+TLE)

    if not Letters_minAss:
        actions.move_to_element(react_element).click().perform()
    else:
        actions.move_to_element(react_element).click().send_keys(desiredOption).perform(); sleep(1)

    # 2. Esperar as opções aparecerem
    opcao_desejada = desiredOption  # Altere para "Não" se quiser essa opção

    opcao_xpath = f"//div[contains(@class, 'react-select__option') and text()='{opcao_desejada}']"
    
    
    opcao_element = WebDriverWait(navegador, 15).until(
        EC.element_to_be_clickable((By.XPATH, opcao_xpath))
    )

    # rola a barra de lista:
    navegador.execute_script("arguments[0].scrollIntoView();", opcao_element)

    # 3. Clicar na opção desejada
    actions.move_to_element(opcao_element).click().perform(); 
    sleep(0.5)

    return






def Text(navegador, label, text, longtext=""):

    # Define campo de texto:
    label_element = navegador.find_element(By.XPATH, f"//label[contains(text(), '{label}')]")

    if label_element:
        if not longtext:
            input_element = label_element.find_element(By.XPATH, "./following-sibling::input")
        else:
            input_element = label_element.find_element(By.XPATH, f"./following-sibling::{longtext}")
        
        input_element.send_keys(text)  # Digita o preço no campo
    
    # rola pro elemento:
    navegador.execute_script("arguments[0].scrollIntoView();", input_element); sleep(0.5)
    sleep(0.5)

    return

def InputDater(navegador, data, index, label=""):
    
    data = data.replace('/','')
    # print(data)

    # Aguarda até que os dois inputs estejam presentes na página
    data_inputs = WebDriverWait(navegador, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.form-group input[type='date'].form-control"))
    )

    # rola pro elemento:
    label_element = navegador.find_element(By.XPATH, f"//label[contains(text(), '{label}')]")
    # navegador.execute_script("arguments[0].scrollIntoView();", label_element); sleep(0.5); sleep(0.5)
    navegador.execute_script("arguments[0].scrollIntoView();", data_inputs[index]); sleep(0.5); sleep(0.5)

    if len(data_inputs) >= 2:
        data_inputs = data_inputs[index]

        # Obtém o tamanho e posição do input
    size = data_inputs.size
    # location = data_inputs.location

    # Calcula a posição do canto esquerdo (evita clicar no ícone de calendário)
    offset_x = 5   # Posição um pouco à direita da borda esquerda
    offset_y = size['height'] // 2  # Mantém o clique centralizado na altura

    # Move o cursor até o canto esquerdo e clica
    actions = ActionChains(navegador)
    actions.move_to_element_with_offset(data_inputs, offset_x, offset_y).click().send_keys(data).perform()

    sleep(0.5)
    return






def validaCEP(navegador):
    # Redundante só simula o press Enter pra validar o CEP Define Complemento:
    Text(navegador=navegador, label="Complemento", text=""); sleep(0.5)

    i=0
    while i<4: 
        # Verifica o CEP
        
        label_element = navegador.find_element(By.XPATH, f"//label[contains(text(), 'Estado')]")

        if label_element:
            # print(label_element.find_element(By.XPATH, "./following-sibling::input").get_attribute("value"))
            # print(label_element.find_element(By.XPATH, f"./following-sibling::div[contains(@class, 'react-select-container')]").text)
            sleep(0.5)
            if label_element.find_element(By.XPATH, f"./following-sibling::div[contains(@class, 'react-select-container')]").text != 'Selecione':
                break
        # print(i)
        i=i+1

    if label_element.find_element(By.XPATH, f"./following-sibling::div[contains(@class, 'react-select-container')]").text != 'Selecione': 
        return 'Ok'
    else: 
        return None
    


def PreencheLogo(navegador, url):
    # Preenche a logo:
    import requests
    from Pillow import processar_imagem
    import os

    # url = "https://prod-files-secure.s3.us-west-2.amazonaws.com/36836fd5-9cd8-8151-b581-00035c90b677/a9cbf016-27e4-4f2c-8e4c-143d1c40c9a8/Logo_WHY.png?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZI2LB4663KXAL4AF%2F20250718%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20250718T180506Z&X-Amz-Expires=3600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEHkaCXVzLXdlc3QtMiJIMEYCIQD1UiBANtdiegncygK4l1sMEO9429pPQSabwSThl9sBbgIhALuN2IhkHefDVf91M%2BXaMhczHJefLr4dMLKi5PQ2VqBYKogECJL%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEQABoMNjM3NDIzMTgzODA1IgyrR3%2B3RxnL69fLRGEq3AN%2B0MHo35M0yhENRcZnAmAB%2BXo%2FUUFe7e%2BFFUPE1wUGjCOnil7ydIIsY4YdTVsgiPSPFb8eyZribk0sgmCV5uZE9sNOQJSCPtUYkedExENRHz%2BAggl5tOLD3EBwozVoPFmOHCFgd7LdsDbaNUgFRP7Ya97o1TxfK%2Ft3jn74ePpnnLNnAyzANieGAdKNG9mwuLvHnNtaExgS6dxqiXTS%2BvluzLl20EFtk2Okdyd4O08Yij6YHPOfOXIeKW0ujnXZZ6yyK1lr6778tM4zTo%2BhLdCFcJltmRpIu%2B21kpgkqRHJJqrCjxTYFOsgYZhmyYgn%2FLNp8KilpT%2BVW9RmGPT7mXhoGdeJko1%2BsrWdNAuiEK2flhy51XuvgWuMHv2oZ9lU19QOjUrEgEoURSm%2B0wkKtfZYDdly7GgkYGTamyJpIj1HNxn8ET8JFz4mygPaKd48l8TJIvwdtCVPaGmZWB3LPej0PYP7iXGK0aEivbfjzqJvDnEJ6xRVY%2FT7WhgPIoWBDkH%2BscI%2BGddnqbCKTkvN1%2Fo%2F5WrBiIS41M6knI7QoYIExa3ZFoh%2Fbgf3Goxf8QMxpCzT7N%2B6eI9bCAaGuYiHZ7LuSh2wMy801HlQEYatlezSY%2BRLPjSO%2BNS43WFjVTDFgOrDBjqkAeLcvQD0w65wsmWKQ2IHJt2H990neWctoj89gE2fTKoGPNpD3v4OinbACRZjqv8zrQTeEqAwcJIoxDZpOdgOnOX6%2BoUukAlDzBM7Ah8t9qOdCTes9D1ilvDu4Ibmo0Rp3qVzmX1IcfHovBWd1pShEixff5W5Rqs%2BFA27BisEk%2Bd5hwatn1skCxxRQQspgDXX2HsndnHYsZxFouoTCpj66JmcfYnf&X-Amz-Signature=4bd0fdbee62a258be9c957dcca0cb4fa84f2222870c0a17afefad7f291a16196&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject"
    resp = requests.get(url)
    # print(resp)
    # caminho_arquivo = "tmp_logo.png"
    base_dir = os.path.dirname(os.path.abspath(__file__))
    caminho_arquivo = os.path.join(base_dir, "tmp_logo.png")

    with open(os.path.abspath(caminho_arquivo), "wb") as f:
        f.write(resp.content)

    print("Gemeines")

    # Layout novo (div.vp-drop) com fallback para o antigo (div.dropContainter).
    file_input = navegador.find_element(By.CSS_SELECTOR, "div.vp-drop input[type='file'], div.dropContainter input[type='file']")

    processar_imagem(os.path.abspath(caminho_arquivo), os.path.abspath(caminho_arquivo))
    file_input.send_keys(os.path.abspath(caminho_arquivo))

    # Wait for Cropper
    WebDriverWait(navegador, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".cropper-container"))); sleep(0.5)

    botao_continuar = WebDriverWait(navegador, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Confirmar']"))
    )
    botao_continuar.click(); sleep(1)

# PreencheLogo("","https://prod-files-secure.s3.us-west-2.amazonaws.com/36836fd5-9cd8-8151-b581-00035c90b677/a9cbf016-27e4-4f2c-8e4c-143d1c40c9a8/Logo_WHY.png?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZI2LB4664NR7CL2O%2F20250721%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20250721T173617Z&X-Amz-Expires=3600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEML%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLXdlc3QtMiJGMEQCIGqqzcwHm0yWC%2BJfSjtf7gpQ895GCUPsn%2B9Me4LsoCZWAiBEwVVRGVxnGEQlivLlXPhbbaOZMwVST4kpuFdJLdn5vyqIBAjb%2F%2F%2F%2F%2F%2F%2F%2F%2F%2F8BEAAaDDYzNzQyMzE4MzgwNSIMgkryFMnDRcsPNT68KtwDEthdJsGyIGDX1LwT0Y47DaBaaQC6uqFAGLedvGylP7Y4p4o%2F%2BX9573%2BXXDHib3nTE8jSIT9ccl5bFadq16KxQRjL2HVkxxI8R%2BnJur7iri1PQbEirPY043UK9LH99B9i8f18e6BaU56tob%2BBmyyGzckXbHYHyg6UAMTExRxLEzDP0VaJ5%2Bze3fXKZOAQ2%2ByJAXroGD8UDsEXOGdOsUeRfXnNoQw0vnkE1yh2FPME%2BYqjxEtM13va3k6TEhyxUlcHRQvCRgscwJbiFxLnyTd65IKsDEvO5aExtOhBENDbDSzKlfz3VUMbNiaLrxiSUONMxm7hYDkN%2B%2By%2B4OIi53o0s965GImUCtUKSSXwSXGHlbJNM51tjyT%2B2t%2F39l4pZjqShhD1YoJJIzybKbb%2FpYFP61%2BgDDMQfdmSChX3%2BYT6%2F%2FT8kgtZFNSeL4rlKJosyNcvnenvpGPQe%2F4TQbzcd312mmKUW%2FHd4hZxW9EazbjIByS9tRLes4RE91nhBt3zSKqdEcdnEBTK%2FJMn1NO6V1eaO8R4u4pWYYqSepMMprGeSxMkr5NUsxNv2xYL5CyL%2FDwiQtuLeTHP%2FkGqUGUEw%2FbjdQeo79Z2ukvBrZ54X8RcS5kgg7zB1pF7LCwzDsIwhfP5wwY6pgHrAMWEsQRnTjYK85FqN0cZCjRuUGJarnlGvupaGPYy1eB02izrIF2FRrm6my22Kn1W4ijpUupQSStpRothljZ8LDNx%2F5PgkvkQ8yDNVfST8pbfVqbBZi3cVLqg0XAfzPIlMQOZ3unyyPlLC6lGMSE3dxB0smv9aHYCMGOgJCB5LT2aA15vbVz0gfsJILLg3I%2BQZWSS71VXfNBylvR0BZCjNp3R45GB&X-Amz-Signature=9febaf3e777f91392e572b3ac6b3d40efa83a876119b1c95b91abac0bbecc43f&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject")
# PreencheLogo('',"""https://prod-files-secure.s3.us-west-2.amazonaws.com/36836fd5-9cd8-8151-b581-00035c90b677/a9cbf016-27e4-4f2c-8e4c-143d1c40c9a8/Logo_WHY.png?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZI2LB466XSMXH2LC%2F20250721%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20250721T162859Z&X-Amz-Expires=3600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEMD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLXdlc3QtMiJHMEUCIQDTln0q7Kw1ST985wlGGjReSZRPzWJ%2BZ%2BMe0hJQZGUcNQIgeFkKfoD0pUQNg3yF4DCbWRmW1jMuZJaeJOUZ1a6xu7gqiAQI2f%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FARAAGgw2Mzc0MjMxODM4MDUiDDAeUNKRKodRgHY3RSrcA0ldVG%2B31cWZowsbPChxdHTGlzioaqUaTNvji0khdaBGGfjTHesZnyc7gCOoy35wuwa2ZN2STBAN8t8TlzZOweRMef0OUdCEw6T5GLGO55HQ5HuLkphyhggSaN3%2FbOgLGItSWq5CZxcVFZZhh6bL%2B5EDWcG2SKcmjH8txcUww17pay4gnHFcY1xXWIuSDWQEUrkXCTKvziINMUv%2BCRrYStkuLqqNbUoS%2FtovRoQYBRW7behWnKyRSzvVEbbujhpfzTxnj%2BB36ZL6MQqs34MmTkPAXa9DfEzL7eERpCqFhIJQ6EK7GR5jDzxjhOWCKpRSshQ4Fk%2BFyTNpi8GQ9oiyfSASvpnQgYUj03zK3WMH2y9FqLKf2a3%2BQAdWj%2Fxa7SOBUoOAfEneAbYFPimkfkgp90fa%2F%2B94gjHgWcV6gjAGTLWsGOGURzszYmi7wfwgDiG8gS3YK8nbMXzYkmd5KMSg29DYxcWWjupDjm4zkGk0OIe5AVGxLp0jmHWDKsFtzNc8roABNYMxGmeoiq0ZWoigXnKlo6dzYwPiFhzvaUk3NSN0eEumJl%2Byo9q%2BEebpuwNq25EaIl%2FkcJUE3d8GIxCq4d5dLZmBmQ9h7FCaTSgMPfvGcXlq13Q0wE5Or3QIMK3O%2BcMGOqUBYrKvN4Nm9tF4lVauKbuq2ZzyjklimJQeqSlSZdiJPOv8beVqB%2BDC9Qo81ceKh81JEZSNVfFTMcIVPVx8Y3DgI1Uhz4WFg13eO%2FcCgs1DjZmxvuJWyMnJf%2FhSdB1HAArXQx3JCvYIkLO5iP7e%2BBSpJucK6UZNZGBJKjr1YSiKIwr11cZBRHZgVlRV24275Hwa%2FbteeOYcsSkZObc3oGQFDQKfmDfy&X-Amz-Signature=b0a2601218d7f63166f649601ccae6a836a3bf87210a92dba9fbd51e5e4ae5f7&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject""")