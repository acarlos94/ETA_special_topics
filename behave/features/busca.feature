# language: pt
Funcionalidade: Busca de rotas

  Cenário: CT-01 - Busca de rota válida sem login
    Dado que abro o aplicativo OurBus sem fazer login
    Quando escolho a origem "New York" e seleciono "New York, NY"
    E escolho o destino "Washington" e seleciono "Washington, DC"
    E escolho a data daqui a 3 dias
    E toco em buscar
    Então vejo a lista de viagens com horário, embarque, duração e tarifa