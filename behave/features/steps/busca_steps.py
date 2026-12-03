import re

from datetime import date, timedelta
from behave import given, when, then
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.locators import TelaBusca, TelaCidade, TelaData, SheetRetorno, TelaResultados


# ---------- Funções de apoio ----------
def preencher(locator, **valores):
    """Troca os {placeholders} do locator pelos valores informados."""
    por, expressao = locator
    return por, expressao.format(**valores)


def esperar(context, locator):
    return context.wait.until(EC.visibility_of_element_located(locator))


def clicar(context, locator):
    context.wait.until(EC.element_to_be_clickable(locator)).click()


def escolher_cidade(context, titulo, digitado, sugestao):
    esperar(context, titulo)
    campo = esperar(context, TelaCidade.CAMPO_TEXTO)
    campo.click()  # sem este clique o app não filtra as sugestões
    campo.send_keys(digitado)
    clicar(context, preencher(TelaCidade.SUGESTAO, cidade=sugestao))


# ---------- Steps ----------
@given("que abro o aplicativo OurBus sem fazer login")
def abrir_app(context):
    esperar(context, TelaBusca.CAMPO_ORIGEM)


@when('escolho a origem "{digitado}" e seleciono "{sugestao}"')
def escolher_origem(context, digitado, sugestao):
    clicar(context, TelaBusca.CAMPO_ORIGEM)
    escolher_cidade(context, TelaCidade.TITULO_ORIGEM, digitado, sugestao)


@when('escolho o destino "{digitado}" e seleciono "{sugestao}"')
def escolher_destino(context, digitado, sugestao):
    escolher_cidade(context, TelaCidade.TITULO_DESTINO, digitado, sugestao)


@when("escolho a data daqui a {dias:d} dias")
def escolher_data(context, dias):
    alvo = date.today() + timedelta(days=dias)
    mes_ano = f"{alvo.strftime('%B')} {alvo.year}"

    clicar(context, TelaBusca.CAMPO_DATA)
    esperar(context, TelaData.TITULO)
    clicar(context, preencher(TelaData.DIA, mes_ano=mes_ano, dia=alvo.day))
    clicar(context, TelaData.BOTAO_CONTINUAR)


@when("toco em buscar")
def tocar_buscar(context):
    clicar(context, TelaBusca.BOTAO_BUSCAR)
    # O app pode perguntar sobre viagem de volta; se perguntar, seguimos sem retorno
    try:
        WebDriverWait(context.driver, 5).until(
            EC.visibility_of_element_located(SheetRetorno.TITULO))
        clicar(context, SheetRetorno.CONTINUAR_SEM_RETORNO)
    except TimeoutException:
        pass


@then("vejo a lista de viagens com horário, embarque, duração e tarifa")
def validar_lista(context):
    esperar(context, TelaResultados.CARTAO_VIAGEM)
    cartao = context.driver.find_elements(*TelaResultados.CARTAO_VIAGEM)[0]
    linhas = cartao.get_attribute("content-desc").split("\n")

    horarios = [l for l in linhas if re.fullmatch(r"\d{2}:\d{2} [AP]M", l)]
    tarifas = [l for l in linhas if re.fullmatch(r"\$\d+\.\d{2}/pax", l)]
    duracoes = context.driver.find_elements(*TelaResultados.DURACAO)

    assert len(horarios) == 2, f"Esperava horário de saída e chegada, veio {horarios}"
    assert len(tarifas) == 1, f"Esperava 1 tarifa, veio {tarifas}"
    assert linhas[linhas.index(horarios[0]) + 1], "Ponto de embarque vazio"
    assert len(duracoes) >= 1, "Nenhuma duração encontrada"


@when('digito "{texto}" no campo de destino')
def digitar_destino(context, texto):
    esperar(context, TelaCidade.TITULO_DESTINO)
    campo = esperar(context, TelaCidade.CAMPO_TEXTO)
    campo.click()  # sem este clique o app não filtra as sugestões
    campo.send_keys(texto)


@when("escolho a data {dia:d}/{mes:d}/{ano:d}")
def escolher_data_fixa(context, dia, mes, ano):
    alvo = date(ano, mes, dia)
    mes_ano = f"{alvo.strftime('%B')} {alvo.year}"

    clicar(context, TelaBusca.CAMPO_DATA)
    esperar(context, TelaData.TITULO)

    dia_locator = preencher(TelaData.DIA, mes_ano=mes_ano, dia=alvo.day)
    for _ in range(10):  # rola o calendário até o dia aparecer (máximo 10 vezes)
        if context.driver.find_elements(*dia_locator):
            break
        context.driver.execute_script("mobile: scrollGesture", {
            "left": 100, "top": 700, "width": 880, "height": 1000,
            "direction": "down", "percent": 0.8})

    clicar(context, dia_locator)
    clicar(context, TelaData.BOTAO_CONTINUAR)


@then('a lista de destino não oferece "{cidade}"')
def cidade_nao_oferecida(context, cidade):
    esperar(context, TelaCidade.RESULTADOS)  # a lista já carregou
    sugestao = preencher(TelaCidade.SUGESTAO, cidade=cidade)
    # until_not espera a sugestão sumir; se continuar visível por 5s, o teste falha
    WebDriverWait(context.driver, 5).until_not(
        EC.visibility_of_element_located(sugestao),
        f"'{cidade}' apareceu na lista de destino")


@then("vejo a mensagem de que não há viagens na data e a sugestão da próxima data")
def validar_estado_vazio(context):
    mensagem = esperar(context, TelaResultados.SEM_VIAGENS)
    texto = mensagem.get_attribute("content-desc")
    assert "Next available bus" in texto, f"Sem sugestão de próxima data: {texto!r}"
