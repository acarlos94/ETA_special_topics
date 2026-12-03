# Automação de Testes Mobile – OurBus (Android)

Mini projeto de automação de testes mobile da disciplina **Tópicos Especiais 1**, do curso de
**Especialização em Testes Ágeis** da **CESAR School**.

- **Autor:** Antonio Silva

## Objetivo

Automatizar, com **Appium** e **behave (BDD)**, os dois primeiros casos de teste da
funcionalidade de busca de rotas do aplicativo **OurBus** para Android, definidos no
documento de análise do aplicativo (item 3).

## Casos de teste automatizados

| ID | Cenário | O que valida |
|---|---|---|
| CT-01 | Busca de rota válida sem login | Com o app recém-aberto, sem conta, buscar New York, NY → Washington, DC em uma data futura e visualizar a lista de viagens com horário, embarque, duração e tarifa |
| CT-02a | Origem igual ao destino | Com New York, NY como origem, o app não oferece New York, NY na lista de destino |
| CT-02b | Busca sem viagens na data | Para uma data sem partidas, o app mostra a mensagem de que não há ônibus e sugere a próxima data disponível |

Os casos CT-03 a CT-06 do documento **não** fazem parte deste projeto.

## Tecnologias

- Python
- [behave](https://behave.readthedocs.io/) 1.3.3 – BDD com cenários em português
- [Appium](https://appium.io/) 3.x com o driver UiAutomator2
- Appium-Python-Client 6.1.6 e Selenium 4.52.0
- Appium Inspector (apoio para mapear os elementos das telas)

## Estrutura do projeto

```
.
├── docs/
│   └── Analise_de_Aplicativo_OurBus_Android-Antonio.pdf   # documento de análise do app
├── behave/
│   └── features/
│       ├── busca.feature          # cenários CT-01, CT-02a e CT-02b (Gherkin em português)
│       ├── environment.py         # abre e fecha o app a cada cenário
│       ├── pages/
│       │   ├── __init__.py
│       │   └── locators.py        # seletores dos elementos, organizados por tela
│       └── steps/
│           └── busca_steps.py     # implementação dos steps
├── requirements.txt
└── README.md
```

## Pré-requisitos

- Python 3.14.4
- Node.js e Appium 3.x com o driver `uiautomator2`
  (`appium driver install uiautomator2`)
- Android SDK Platform-Tools (`adb`) no PATH
- Celular Android com **depuração USB** ativada, conectado ao computador e autorizado
  (`adb devices` deve listar o aparelho como `device`)
- Aplicativo **OurBus** instalado no celular (pacote `com.ourbus.commuter`)

## Instalação

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Como executar

1. Em um terminal, suba o servidor do Appium e deixe-o aberto:

   ```powershell
   appium
   ```

2. Feche o Appium Inspector, se estiver aberto (duas sessões no mesmo aparelho conflitam).
3. Em outro terminal, com o ambiente virtual ativo, na pasta behave:

   ```powershell
   behave -f plain                      # todos os cenários
   behave -n "CT-01" -f plain           # apenas o CT-01
   behave -n "CT-02a" -f plain          # apenas o CT-02a
   behave -n "CT-02b" -f plain          # apenas o CT-02b
   ```

## Decisões e observações

- **Estado limpo:** a cada cenário o app é aberto com os dados limpos (`noReset=False`),
  simulando a primeira abertura, sem conta autenticada.
- **Locators:** como o app não expõe `resource-id`, os elementos são localizados pelo
  `content-desc`, via XPath. Todos ficam em `behave/features/pages/locators.py`.
- **Digitação de cidade:** é necessário tocar no campo antes de digitar; sem o toque, o app
  não filtra a lista de sugestões.
- **Desempenho:** `waitForIdleTimeout` é definido como 0 em `environment.py`, porque a tela
  inicial tem animações contínuas e o Appium ficava aguardando a tela ficar ociosa.
- **Sheet de retorno:** após tocar em Buscar, o app pode exibir o aviso "Two trips, one
  booking fee"; o teste segue com **Continue without return**.

## Limitações conhecidas

- O CT-02b usa **data fixa** (06/04/2027). Ele deixará de funcionar quando essa data passar, ou
  se o app passar a ter viagens nela. Nesse caso, escolha outra data sem partidas.
- O CT-01 usa uma data relativa (hoje + 3 dias) e depende de haver viagens
  New York → Washington nessa data.
- Os testes dependem do conteúdo real do aplicativo (cidades, horários e disponibilidade) e
  de conexão com a internet.
- Os cenários foram executados em um único dispositivo Android físico.