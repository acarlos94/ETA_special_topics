import time
import re

from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from appium.webdriver.common.appiumby import AppiumBy
from datetime import date, timedelta

from features.pages.locators import TelaBusca, TelaCidade, TelaData, SheetRetorno, TelaResultados

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.app_package = "com.ourbus.commuter"
options.no_reset = False
options.auto_grant_permissions = True

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 5)

def escolher_cidade(driver, wait, titulo, cidade_digitada, sugestao_exata):
    wait.until(EC.visibility_of_element_located(titulo))
    campo = wait.until(EC.visibility_of_element_located(TelaCidade.CAMPO_TEXTO))
    campo.click()
    campo.send_keys(cidade_digitada)
    by, valor = TelaCidade.SUGESTAO
    wait.until(EC.element_to_be_clickable((by, valor.format(cidade=sugestao_exata)))).click()


try:
    wait.until(EC.element_to_be_clickable(TelaBusca.CAMPO_ORIGEM)).click()
    escolher_cidade(driver, wait, TelaCidade.TITULO_ORIGEM, "New York", "New York, NY")
    escolher_cidade(driver, wait, TelaCidade.TITULO_DESTINO, "Washington", "Washington, DC")

    wait.until(EC.visibility_of_element_located(TelaBusca.CAMPO_DATA))
    print("OK: origem e destino selecionados, app voltou para a tela de busca")
    alvo = date.today() + timedelta(days=3)
    mes_ano = f"{alvo.strftime('%B')} {alvo.year}"
    texto_data = f"{alvo.strftime('%a')}, {alvo.strftime('%d')} {alvo.strftime('%b')}"

    wait.until(EC.element_to_be_clickable(TelaBusca.CAMPO_DATA)).click()
    wait.until(EC.visibility_of_element_located(TelaData.TITULO))

    by, valor = TelaData.DIA
    dia = (by, valor.format(mes_ano=mes_ano, dia=alvo.day))
    print("Elementos do dia encontrados:", len(driver.find_elements(*dia)))
    wait.until(EC.element_to_be_clickable(dia)).click()
    wait.until(EC.element_to_be_clickable(TelaData.BOTAO_CONTINUAR)).click()

    campo_data = wait.until(EC.visibility_of_element_located(TelaBusca.CAMPO_DATA))
    campo_data = wait.until(EC.visibility_of_element_located(TelaBusca.CAMPO_DATA))
    atual = campo_data.get_attribute("content-desc")
    assert texto_data in atual, f"Data incorreta: esperado '{texto_data}', veio {atual!r}"
    print("Data OK:", repr(atual))

    wait.until(EC.element_to_be_clickable(TelaBusca.BOTAO_BUSCAR)).click()

    # Sheet de retorno: aparece depois de Search; tratamos como opcional
    try:
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(SheetRetorno.TITULO))
        wait.until(EC.element_to_be_clickable(SheetRetorno.CONTINUAR_SEM_RETORNO)).click()
        print("Sheet de retorno tratado")
    except TimeoutException:
        print("Sheet de retorno nao apareceu")

    wait.until(EC.visibility_of_element_located(TelaResultados.CARTAO_VIAGEM))
    cartoes = driver.find_elements(*TelaResultados.CARTAO_VIAGEM)
    print("Viagens disponiveis:", len(cartoes))

    linhas = cartoes[0].get_attribute("content-desc").split("\n")
    print("Linhas do 1o cartao:", linhas)

    horarios = [l for l in linhas if re.fullmatch(r"\d{2}:\d{2} [AP]M", l)]
    tarifas = [l for l in linhas if re.fullmatch(r"\$\d+\.\d{2}/pax", l)]
    print("Horarios:", horarios)
    print("Tarifa:", tarifas)
    if horarios:
        print("Embarque:", linhas[linhas.index(horarios[0]) + 1])

    duracoes = driver.find_elements(*TelaResultados.DURACAO)
    print("Duracoes:", [d.get_attribute("content-desc") for d in duracoes])
finally:
    driver.quit()