from appium.webdriver.common.appiumby import AppiumBy


class TelaBusca:
    CAMPO_ORIGEM = (AppiumBy.XPATH, '//android.widget.ImageView[contains(@content-desc, "Starting")]')
    CAMPO_DESTINO = (AppiumBy.XPATH, '//android.view.View[@content-desc="Heading To"]')
    CAMPO_DATA = (AppiumBy.XPATH, '//android.view.View[contains(@content-desc, "Departure")]')
    BOTAO_BUSCAR = (AppiumBy.XPATH, '//*[@content-desc="Search"]')


class TelaCidade:
    TITULO_ORIGEM = (AppiumBy.XPATH, '//android.view.View[@content-desc="Boarding Point"]')
    TITULO_DESTINO = (AppiumBy.XPATH, '//android.view.View[@content-desc="Drop-off Location"]')
    CAMPO_TEXTO = (AppiumBy.XPATH, '//android.widget.EditText')
    # {cidade} é preenchido depois, com o nome completo da sugestão
    SUGESTAO = (AppiumBy.XPATH, '//android.view.View[@content-desc="{cidade}"]')
    RESULTADOS = (AppiumBy.XPATH, '//android.view.View[@content-desc="Search Results"]')


class TelaData:
    TITULO = (AppiumBy.XPATH, '//android.view.View[@content-desc="Choose Date"]')
    # {mes_ano} ex.: "December 2026"; {dia} ex.: 3
    DIA = (AppiumBy.XPATH, '//android.view.View[@content-desc="{mes_ano}"]//android.view.View[@content-desc="{dia}"]')
    BOTAO_CONTINUAR = (AppiumBy.XPATH, '//android.view.View[@content-desc="Continue"]')


class SheetRetorno:
    TITULO = (AppiumBy.XPATH, '//android.view.View[@content-desc="Two trips, one booking fee"]')
    CONTINUAR_SEM_RETORNO = (AppiumBy.XPATH, '//*[@content-desc="Continue without return"]')


class TelaResultados:
    # Só viagens disponíveis: o cartão "Sold Out" não tem tarifa
    CARTAO_VIAGEM = (AppiumBy.XPATH, '//android.view.View[contains(@content-desc, "/pax")]')
    DURACAO = (AppiumBy.XPATH, '//android.widget.ImageView[contains(@content-desc, " Trip")]')
    SEM_VIAGENS = (AppiumBy.XPATH, '//android.view.View[contains(@content-desc, "No buses available")]')
