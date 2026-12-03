# language: pt
Funcionalidade: Busca de rotas

  Cenário: CT-01 - Busca de rota válida sem login
    Dado que abro o aplicativo OurBus sem fazer login
    Quando escolho a origem "New York" e seleciono "New York, NY"
    E escolho o destino "Washington" e seleciono "Washington, DC"
    E escolho a data daqui a 3 dias
    E toco em buscar
    Então vejo a lista de viagens com horário, embarque, duração e tarifa


  Cenário: CT-02a - Origem igual ao destino
    Dado que abro o aplicativo OurBus sem fazer login
    Quando escolho a origem "New York" e seleciono "New York, NY"
    E digito "New York" no campo de destino
    Então a lista de destino não oferece "New York, NY"


  Cenário: CT-02b - Busca sem viagens na data escolhida
    Dado que abro o aplicativo OurBus sem fazer login
    Quando escolho a origem "New York" e seleciono "New York, NY"
    E escolho o destino "Washington" e seleciono "Washington, DC"
    E escolho a data 06/04/2027
    E toco em buscar
    Então vejo a mensagem de que não há viagens na data e a sugestão da próxima data