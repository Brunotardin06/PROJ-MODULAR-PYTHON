import unittest
from datetime import datetime, timedelta
from aluguel.aluguel import  simula_aluguel, efetua_aluguel, recebe_arquivo_alugueis, exibe_aluguel, verifica_aluguel_existente, calculaMulta, devolveVeiculo, geraComprovante,atualizaJsonAluguel
from carro.carro import carregar_carros_de_json
from cadastra_cliente.cadastra_cliente import carregar_clientes
#TODO colocar carregaJson aqui
# ! Para garantir um ambiente de testes controlado, utilizamos outro arquivo JSON para os testes.
carregar_carros_de_json("base/testes/carros_testes.json")
recebe_arquivo_alugueis("base/testes/alugueis_testes.json")
carregar_clientes("base/testes/clientes_testes.json")

# *Teste para SIMULA ALUGUEL

def teste_01_simula_aluguel_data_fim_invalida(self):
    print("Caso de teste 1 - Verifica se a data de fim esta no formato correto - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simula_aluguel("31|01/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim inválida. Use o formato DD/MM/AAAA."})

def teste_02_simula_aluguel_data_fim_inexistente(self):
    print("Caso de teste 2 - Verifica se a data de fim é uma data existente - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simula_aluguel("32/07/2025", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim inválida. Data inexistente."})

def teste_03_simula_aluguel_data_fim_anterior_data_inicio(self):
    print("Caso de teste 3 - Verifica se a data de fim é posterior a data de inicio - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simula_aluguel("01/03/2025", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim deve ser posterior a data de inicio!"})


def teste_04_simula_aluguel_carro_inexistente(self):  
    print("Caso de teste 4 - Verifica se o carro existe na base - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simula_aluguel("15/07/2025", 999)  # Supondo que o carro com id 999 não existe ou está indisponível
    
    self.assertEqual (resultado_obtido, {"status": "erro", "mensagem": "Id não existente em nossa garagem."})

def teste_05_simula_aluguel_carro_indisponivel(self):
    print("Caso de teste 5 - Verifica se o carro está disponível para aluguel - retorna o dicionario com status erro e mensagem apropriada")
    resultado_obtido = simula_aluguel("25/06/2025", 7)  # Supondo que o carro com id 1 está indisponível
    self.assertEqual (resultado_obtido, {"status": "erro", "mensagem": "Veículo não disponível no momento."})

def teste_06_simula_aluguel_veiculo_indisponivel_data(self):
    print("Caso de teste 6 - Verifica se o carro está disponível na data pedida pelo usuário - retorna o dicionario com status erro e mensagem apropriada")
    resultado_obtido = simula_aluguel("05/06/2024", 1)  # Supondo que o carro com id 1 não foi devolvido

def teste_07_simula_aluguel_efetua_simulacao(self): # ! Rever teste (questao dos parametros)
    print("Caso de teste 7 - Verifica se a simulação é feita corretamente - retorna o dicionario com status sucesso e detalhes do aluguel simulado")

    # Supondo que o carro com id 1 está disponível e o período.
    data_hoje = datetime.now()
    data_fim = data_hoje + timedelta(days=4)  # Simulando um aluguel de 4 dias
    periodo = (data_fim - data_hoje).days
    data_hoje = data_hoje.strftime("%d/%m/%Y")  # Formata a data atual para o formato DD/MM/AAAA
    data_fim = data_fim.strftime("%d/%m/%Y")  # Formata a data de fim para o formato DD/MM/AAAA
    resultado_obtido = simula_aluguel(data_fim, 8)
    valor = (periodo-1) * 85.0
    self.assertEqual (resultado_obtido,{"status":"sucesso" , "aluguel": {"id_aluguel": '', "data_inicio": data_hoje, "data_fim": data_fim, "data_devolucao": '', "id_carro": 8, "status": 1, "cpf_cliente": '', "valor": valor }}) #Supondo que o carro tem preco de 100 reais por dia e o periodo é de 4 dias, logo 400 reais
# *******************************************************************

# *Testes para EFETUA ALUGUEL

# ! IMPORTANTE: É PRECISO FAZER OS MESMOS TESTES DE SIMULA ALUGUEL EM EFETUA ALUGUEL, JÁ QUE HÁ UM ARCO DE CHAMADA ....?
def teste_08_efetua_aluguel_falha_simulacao(self): #TODO melhorar nome
    print("Caso de teste 8 - Caso em que a criação do \"Aluguel Base\" não funciona e retorna um dicionario contendo o campo status como erro ")

    resultado_obtido = efetua_aluguel("02/13/2025", 1, "01006742832")
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Data de fim inválida. Data inexistente."})

def teste_09_efetua_aluguel_cliente_inexistente(self):
    print("Caso de teste 9 - Caso em que o cliente de cpf X não existe em nossa base de dados. Retorna um dicionario com status de erro e uma mensagem apropriada.")

    resultado_obtido = efetua_aluguel("30/10/2025", 10, "01006742832")
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Cliente não encontrado."})

# def teste_10_efetua_aluguel_erro_remove_carro(self):
#     print("Caso de teste 10 - Testa se a função de acesso para remoção do carro alugado funcionou incorretamente. Retorna um dicionario com status erro e uma mensagem apropriada")

#     resultado_obtido = efetua_aluguel("30/10/2025", 1, "01006742832") #? COMO TESTAR ERRO NESSE CASO??? #TODO MUDAR!
#     self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Erro ao remover veículo da garagem."})

def teste_10_efetua_aluguel_aluguel_existente(self):
    print("Caso de teste 10 - Caso em que um aluguel de mesmo id já existe na base de dados. Retorna um dicionario com status erro e uma mensagem apropriada")

    resultado_obtido = efetua_aluguel("30/10/2025", 1, "01006742832", id_aluguel=54664322649765369371832904363577867900)
    
      # ID de aluguel já existente
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Aluguel já existente com esse ID."})


def teste_11_efetua_aluguel_sucesso(self):
    print("Caso de teste 11 - Caso de sucesso para a efetuação de aluguel, retorna um dicionário contendo as informações do aluguel")

    data_hoje = datetime.now()
    data_fim = data_hoje + timedelta(days=4)  # Simulando um aluguel de 4 dias
    periodo = (data_fim - data_hoje).days
    data_hoje = data_hoje.strftime("%d/%m/%Y")  # Formata a data atual para o formato DD/MM/AAAA
    data_fim = data_fim.strftime("%d/%m/%Y")  # Formata a data de fim para o formato DD/MM/AAAA
    resultado_obtido = efetua_aluguel(data_fim, 12, "12201581789", id_aluguel = 125)  #FOI NECESSÁRIO PASSAR O ID_ALUGUEL, POIS ELE É GERADO DE FORMA ALEATÓRIA, E NÃO É POSSÍVEL SABER O ID DO ALUGUEL ANTES DE CRIÁ-LO.
    valor = (periodo-1) * 80.0

    resultado_esperado = {"status": "sucesso", "aluguel": {"id_aluguel": 125, "data_inicio": data_hoje, "data_fim": data_fim, "data_devolucao": '', "id_carro": 12, "status": 1, "cpf_cliente": '12201581789', "valor": valor}}

    self.assertEqual(resultado_obtido, resultado_esperado)  # Supondo que o carro tem preco de 100 reais por dia e o periodo é de 4 dias, logo 400 reais

# *Testes de EXIBE ALUGUEL

def teste_12_exibe_aluguel_usuario_inexistente(self):
    print("Caso de teste 12 - Retorna o inteiro -1 caso o usuário não exista na base de dados")

    resultado_obtido = exibe_aluguel("01006742832")
    self.assertEqual(resultado_obtido, -1)


def teste_13_exibe_aluguel_sucesso(self):
    print("Caso de teste 13 - Exibe os dados do aluguel com sucesso, retornando um dicionário com as informações do aluguel")

    resultado_obtido = exibe_aluguel("07963001783")
    resultado_esperado = [{
        "id_aluguel": 23,
        "data_inicio": "15/06/2025",
        "data_fim": "25/06/2025",
        "data_devolucao": "25/06/2025",
        "id_carro": 4,
        "cpf_cliente": "07963001783",
        "valor": 720.0,
        "status": 0
    }]
    self.assertEqual(resultado_obtido, resultado_esperado)


# * Testes Verifica Aluguel Existente

def teste_14_verifica_aluguel_existente_insucesso(self):
    print("Caso de teste 14 - Verifica se o aluguel existe na base de dados, retornando False caso não exista")

    resultado_obtido = verifica_aluguel_existente(1006742832)
    self.assertEqual(resultado_obtido, False)


def teste_15_verifica_aluguel_existente_sucesso(self):
    print("Caso de teste 15 - Verifica se o aluguel existe na base de dados, retornando True caso exista")
    resultado_obtido = verifica_aluguel_existente(12345678901234567890123456789012345678)
    self.assertEqual(resultado_obtido, True)

# * Testes Atualiza_Aluguel

def teste_16_atualiza_aluguel_sucesso(self):
    print("Caso de teste 16 - Atualiza o aluguel com sucesso, retornando True")

    resultado_obtido = verifica_aluguel_existente(12345678901234567890123456789012345678)
    self.assertEqual(resultado_obtido, True)

def teste_17_atualiza_aluguel_insucesso(self):
    print("Caso de teste 17 - Aluguel a atualizar inexistente, retornando False")

    resultado_obtido = verifica_aluguel_existente(1006742832)
    self.assertEqual(resultado_obtido, False)

def teste_18_calculaMulta_erro_id_aluguel_inexistente(self):
    print("Caso de teste 18 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -1, não calculando o valor da multa")

    resultado_obtido = calculaMulta(4324234)
    self.assertEqual(resultado_obtido, -1)

def teste_19_calculaMulta_aluguel_nao_terminado(self):
    print("Caso de teste 19 - Caso em que o ID do aluguel passado como parâmetro ainda não terminou. Retorna -3, não calculando o valor da multa")

    resultado_obtido = calculaMulta(1234567890435334)
    self.assertEqual(resultado_obtido, -3)

def teste_20_calculaMulta_retorna_multa(self):
    print("Caso de teste 20 - Testa se a data de devolução é maior que a data de fim estabelecida no aluguel passado como parâmetro - Retorna o valor da multa")

    resultado_obtido = calculaMulta(88531139131241034957043246178441734305)
    assert resultado_obtido > 0

def teste_21_devolveVeiculo_erro_id_aluguel_inexistente(self):
    print("Caso de teste 21 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -2, não efetuando a devolução do veículo")

    resultado_obtido = devolveVeiculo(24320404484399347975999375432, '1234567890', '15/08/2027')
    self.assertEqual(resultado_obtido, -2)


def teste_22_devolveVeiculo_aluguel_terminado(self):
    print("Caso de teste 22 - Caso em que o ID do aluguel passado como parâmetro ainda não terminou. Retorna -2, não devolvendo o veículo")

    resultado_obtido = devolveVeiculo(12345678901234567890123456789012345678, "12201581789", '15/08/2027')
    self.assertEqual(resultado_obtido, -3)


def teste_23_devolveVeiculo_cpf_diferente(self):
    print("Caso de teste 23 - Caso em que o cpf passado como parâmetro é diferente daquele registrado no aluguel. Retorna -1, não efetuando a devolução do veículo")

    resultado_obtido = devolveVeiculo(1234567890435334, '12655270754', '15/08/2027')
    self.assertEqual(resultado_obtido, -1)


def teste_24_devolveVeiculo_data_devolucao_menor_data_fim(self):
    print("Caso de teste 24 - Caso em que a data de devolução passada é menor que a data de fim. Retorna -5. ", end='')

    resultado_obtido = devolveVeiculo(1234567890435334, "01585448702", '10/07/2025')
    self.assertEqual(resultado_obtido, -5)

def teste_25_devolveVeiculo_efetua_devolucao(self):
    print("Caso de teste 25 - Caso de sucesso de devolução do veículo. Retorna 0, validando a devolução")

    resultado_obtido = devolveVeiculo(1234567890435334, "01585448702", '16/07/2025')
    self.assertEqual(resultado_obtido, 0)


def teste_26_geraComprovante_erro_id_aluguel_inexistente(self):
    print("Caso de teste 26 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -1, sem gerar o comprovante")

    resultado_obtido = geraComprovante(450345340953)
    self.assertEqual(resultado_obtido, -1)

def teste_27_geraComprovante_aluguel_nao_terminado(self):
    print("Caso de teste 27 - Caso em que que o ID do aluguel passado como parâmetro ainda não terminou. Retorna -2, sem gerar o comprovante")

    resultado_obtido = geraComprovante(234)
    self.assertEqual(resultado_obtido, -2)

def teste_28_geraComprovante_gera_comprovante(self):
    print("Caso de teste 28 - Caso em que o comprovante de um aluguel é gerado - Retorna a string do comprovante.")

    resultado_obtido = geraComprovante(12345678901234567890123456789012345678)
    assert type(resultado_obtido) == str
# --------- 0  (JSON válido) ----------
def teste_29_recebe_ok(self):
    print("Teste 29 – JSON válido retorna 0")
    retorno = recebe_arquivo_alugueis("base/testes/alugueis_testes.json")   
    self.assertEqual(retorno, 0)


# --------- -1 (JSON mal-formado) ----------
def teste_30_recebe_json_invalido(self):
    print("Caso de teste 30 - Carrega carros do JSON")
    # Verifica se a lista de alugueis foi carregada corretamente
    self.assertEqual(recebe_arquivo_alugueis("base/testes/alugueis_com_ERRO.json"), -1)


# --------- -2 (arquivo inexistente) ----------
def teste_31_recebe_caminho_inexistente(self):
    print("Caso de teste 31 - Carrega de JSON inexistente")
    retorno = recebe_arquivo_alugueis("arquivo_inexistente.json")
    self.assertEqual(retorno, -2)

def teste_32_atualiza_json_sucesso(self):
    print("Caso de teste 32 - Atualiza o JSON de aluguéis com sucesso, retornando 0")
    # Verifica se a lista de alugueis foi atualizada corretamente
    self.assertEqual(atualizaJsonAluguel("base/testes/alugueis_atualizar_teste.json"), 0)

def teste_33_atualiza_json_falha(self):
    print("Teste 33 - Atualiza JSON falha pois diretorio não existe")
    # cria um caminho para uma pasta que não existe
    r = atualizaJsonAluguel("naoexistente.json")
    self.assertEqual(r, -1)


TestCaseDinamico = type("TestCaseDinamico", (unittest.TestCase,), {#TODO Terminar aqui!!*-
    "teste_01_simula_aluguel_data_fim_invalida": teste_01_simula_aluguel_data_fim_invalida,
    "teste_02_simula_aluguel_data_fim_inexistente": teste_02_simula_aluguel_data_fim_inexistente,
    "teste_03_simula_aluguel_data_fim_anterior_data_inicio": teste_03_simula_aluguel_data_fim_anterior_data_inicio,
    "teste_04_simula_aluguel_carro_inexistente": teste_04_simula_aluguel_carro_inexistente,
    "teste_05_simula_aluguel_carro_indisponivel": teste_05_simula_aluguel_carro_indisponivel,
    "teste_06_simula_aluguel_veiculo_indisponivel_data": teste_06_simula_aluguel_veiculo_indisponivel_data,
    "teste_07_simula_aluguel_efetua_simulacao": teste_07_simula_aluguel_efetua_simulacao,
    "teste_08_efetua_aluguel_falha_simulacao": teste_08_efetua_aluguel_falha_simulacao,
    "teste_09_efetua_aluguel_cliente_inexistente": teste_09_efetua_aluguel_cliente_inexistente,
    "teste_10_efetua_aluguel_aluguel_existente": #TODO MUDAR!
    teste_10_efetua_aluguel_aluguel_existente,
    "teste_11_efetua_aluguel_sucesso": teste_11_efetua_aluguel_sucesso,
    "teste_12_exibe_aluguel_usuario_inexistente": teste_12_exibe_aluguel_usuario_inexistente,
    "teste_13_exibe_aluguel_sucesso": teste_13_exibe_aluguel_sucesso,
    "teste_14_verifica_aluguel_existente_insucesso": teste_14_verifica_aluguel_existente_insucesso,
    "teste_15_verifica_aluguel_existente_sucesso": teste_15_verifica_aluguel_existente_sucesso,
    "teste_16_atualiza_aluguel_sucesso": teste_16_atualiza_aluguel_sucesso,
    "teste_17_atualiza_aluguel_insucesso": teste_17_atualiza_aluguel_insucesso,
    "teste_18_calculaMulta_erro_id_aluguel_inexistente": teste_18_calculaMulta_erro_id_aluguel_inexistente,
    "teste_19_calculaMulta_aluguel_nao_terminado": teste_19_calculaMulta_aluguel_nao_terminado,
    "teste_20_calculaMulta_retorna_multa": teste_20_calculaMulta_retorna_multa,
    "teste_21_devolveVeiculo_erro_id_aluguel_inexistente": teste_21_devolveVeiculo_erro_id_aluguel_inexistente,
    "teste_22_devolveVeiculo_aluguel_terminado": teste_22_devolveVeiculo_aluguel_terminado,
    "teste_23_devolveVeiculo_cpf_diferente": teste_23_devolveVeiculo_cpf_diferente,
    "teste_24_devolveVeiculo_data_devolucao_menor_data_fim": teste_24_devolveVeiculo_data_devolucao_menor_data_fim,
    "teste_25_devolveVeiculo_efetua_devolucao": teste_25_devolveVeiculo_efetua_devolucao,
    "teste_26_geraComprovante_erro_id_aluguel_inexistente": teste_26_geraComprovante_erro_id_aluguel_inexistente,
    "teste_27_geraComprovante_aluguel_nao_terminado": teste_27_geraComprovante_aluguel_nao_terminado,
    "teste_28_geraComprovante_gera_comprovante": teste_28_geraComprovante_gera_comprovante,
    "teste_29_recebe_ok" : teste_29_recebe_ok,
    "teste_30_recebe_json_invalido" : teste_30_recebe_json_invalido,
    "teste_31_recebe_caminho_inexistente" : teste_31_recebe_caminho_inexistente,
    "teste_32_atualiza_json_sucesso" : teste_32_atualiza_json_sucesso,
    "teste_33_atualiza_json_falha" : teste_33_atualiza_json_falha
    
})

unittest.main()
