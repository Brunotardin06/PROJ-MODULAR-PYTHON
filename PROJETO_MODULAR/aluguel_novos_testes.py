import unittest
from aluguel.aluguel import  simulaAluguel, efetuaAluguel, calculaMulta, devolveVeiculo, geraComprovante


def teste_01_simulaAluguel_data_inicio_invalida(self):
    print("Caso de teste 1 - Verifica se a data de inicio esta no formato correto - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("03|01/2024", "05/01/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de início inválida. Use o formato DD/MM/AAAA."})

def teste_02_simulaAluguel_data_fim_invalida(self):
    print("Caso de teste 2 - Verifica se a data de fim esta no formato correto - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("05/01/2024", "31|01/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim inválida. Use o formato DD/MM/AAAA."})

def teste_03_simulaAluguel_data_inicio_inexistente(self):
    print("Caso de teste 3 - Verifica se a data de inicio é uma data existente - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("31/02/2024", "01/03/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de início inválida. Data inexistente."})
def teste_04_simulaAluguel_data_fim_inexistente(self):
    print("Caso de teste 4 - Verifica se a data de fim é uma data existente - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("01/03/2024", "31/02/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim inválida. Data inexistente."})

def teste_05_simulaAluguel_data_fim_anterior_data_inicio(self):
    print("Caso de teste 5 - Verifica se a data de fim é posterior a data de inicio - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("01/03/2024", "01/02/2024", 1)
    
    self.assertEqual (resultado_obtido,{"status": "erro", "mensagem": "Data de fim deve ser posterior a data de inicio!"})


def teste_06_simulaAluguel_carro_indisponivel(self):  
    print("Caso de teste 6 - Verifica se o carro está disponível para aluguel - retorna o dicionario com status erro e mensagem apropriada")

    resultado_obtido = simulaAluguel("01/03/2024", "05/03/2024", 999)  # Supondo que o carro com id 999 não existe ou está indisponível
    
    self.assertEqual (resultado_obtido, {"status": "erro", "mensagem": "Veículo não encontrado em nossa garagem"})

def teste_07_simulaAluguel_efetua_simulacao(self): # ! Rever teste (questao dos parametros)
    print("Caso de teste 7 - Verifica se a simulação é feita corretamente - retorna o dicionario com status sucesso e detalhes do aluguel simulado")

    resultado_obtido = simulaAluguel("01/06/2024", "05/06/2024", 1)
    
    self.assertEqual (resultado_obtido, {"id_aluguel": None, "data_inicio": "01/06/2024", "data_fim": "05/06/2024", "data_devolucao": None, "id_carro": 1, "status": 1, "cpf_cliente": None, "valor": 400.0}) #Supondo que o carro tem preco de 100 reais por dia e o periodo é de 4 dias, logo 400 reais


# ! IMPORTANTE: É PRECISO FAZER OS MESMOS TESTES DE SIMULA ALUGUEL EM EFETUA ALUGUEL, JÁ QUE HÁ UM ARCO DE CHAMADA ....?
def teste_08_efetuaAluguel_falha_simulacao(self): #TODO melhorar nome
    print("Caso de teste 8 - Caso em que a criação do \"Aluguel Base\" não funciona e retorna um dicionario contendo o campo status como erro ")

    resultado_obtido = efetuaAluguel("31/02/2024", "01/03/2024", 1, "01006742832")
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Data de início inválida. Data inexistente."})

def teste_09_efetuaAluguel_cliente_inexistente(self):
    print("Caso de teste 9 - Caso em que o cliente de cpf X não existe em nossa base de dados. Retorna um dicionario com status de erro e uma mensagem apropriada.")

    resultado_obtido = efetuaAluguel("25/10/2025", "30/10/2025", 1, "01006742832")
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Cliente não encontrado."})

def teste_10_efetuaAluguel_erro_remove_carro(self):
    print("Caso de teste 10 - Testa se a função de acesso para remoção do carro alugado funcionou incorretamente. Retorna um dicionario com status erro e uma mensagem apropriada")

    resultado_obtido = efetuaAluguel("25/10/2025", "30/10/2025", 1, "01006742832") #? COMO TESTAR ERRO NESSE CASO??? #TODO MUDAR!
    self.assertEqual(resultado_obtido, {"status": "erro", "mensagem": "Erro ao remover veículo da garagem."})

def teste_11_efetuaAluguel_sucesso(self):
    print("Caso de teste 11 - Caso de sucesso para a efetuação de aluguel, retorna um dicionário contendo as informações do aluguel")

def teste_12_calculaMulta_erro_id_aluguel_inexistente(self):
    print("Caso de teste 11 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -1, não calculando o valor da multa")

    resultado_obtido = calculaMulta(4324234)
    self.assertEqual(resultado_obtido, -1)


def teste_13_calculaMulta_aluguel_nao_terminado(self):
    pass


def teste_14_calculaMulta_sem_multa(self):
    print("Caso de teste 14 - Testa se a data de devolução é maior que a data de fim estabelecida no aluguel passado como parâmetro - Retorna 0, indicando que não há multa")

    resultado_obtido = calculaMulta(23)
    self.assertEqual(resultado_obtido, 0)

def teste_15_calculaMulta_retorna_multa(self):
    print("Caso de teste 15 - Testa se a data de devolução é maior que a data de fim estabelecida no aluguel passado como parâmetro - Retorna o valor da multa")

    resultado_obtido = calculaMulta(54664322649765369371832904363577867900)
    assert resultado_obtido > 0


def teste_16_devolveVeiculo_erro_id_aluguel_inexistente(self):
    print("Caso de teste 16 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -2, não efetuando a devolução do veículo")

    resultado_obtido = devolveVeiculo(24320404432, '1234567890')
    self.assertEqual(resultado_obtido, -2)

def teste_17_devolveVeiculo_aluguel_nao_terminado():
    pass

def teste_18_devolveVeiculo_cpf_diferente(self):
    print("Caso de teste 18 - Caso em que o cpf passado como parâmetro é diferente daquele registrado no aluguel. Retorna -1, não efetuando a devolução do veículo")

    resultado_obtido = devolveVeiculo(23, '12655270754')
    self.assertEqual(resultado_obtido, -1)


def teste_19_devolveVeiculo_data_devolucao_invalida(self):
    pass

def teste_20_devolveVeiculo_data_devolucao_menor(self):
    pass


def teste_21_devolveVeiculo_efetua_devolucao(self):
    pass


def teste_22_geraComprovante_erro_id_aluguel_inexistente(self):
    print("Caso de teste 22 - Caso em que o ID do aluguel passado como parâmetro não existe na lista de aluguéis. Dessa forma, retorna -1, sem gerar o comprovante")

    resultado_obtido = geraComprovante(450345340953)
    self.assertEqual(resultado_obtido, -1)

def teste_23_geraComprovante_aluguel_nao_terminado(self):
    pass

def teste_24_geraComprovante_gera_comprovante(self):
    print("Caso de teste 24 - Caso em que o comprovante de um aluguel é gerado - Retorna a string do comprovante.")

    resultado_obtido = geraComprovante(23)
    assert type(resultado_obtido) == str
TestCaseDinamico = type("TestCaseDinamico", (unittest.TestCase,), {#TODO Terminar aqui!!*-

    "teste_01_simulaAluguel_data_inicio_invalida": teste_01_simulaAluguel_data_inicio_invalida,
    "teste_02_simulaAluguel_data_fim_invalida": teste_02_simulaAluguel_data_fim_invalida,
    "teste_03_simulaAluguel_data_inicio_inexistente": teste_03_simulaAluguel_data_inicio_inexistente,
    "teste_04_simulaAluguel_data_fim_inexistente": teste_04_simulaAluguel_data_fim_inexistente,
    "teste_05_simulaAluguel_data_fim_anterior_data_inicio": teste_05_simulaAluguel_data_fim_anterior_data_inicio,
    "teste_06_simulaAluguel_carro_indisponivel": teste_06_simulaAluguel_carro_indisponivel,
    "teste_07_simulaAluguel_efetua_simulacao": teste_07_simulaAluguel_efetua_simulacao,
    "teste_08_efetuaAluguel_falha_simulacao": teste_08_efetuaAluguel_falha_simulacao,
    "teste_09_efetuaAluguel_cliente_inexistente": teste_09_efetuaAluguel_cliente_inexistente,
    "teste_10_efetuaAluguel_erro_remove_carro": teste_10_efetuaAluguel_erro_remove_carro,
    "teste_11_efetuaAluguel_sucesso": teste_11_efetuaAluguel_sucesso,
    "teste_12_calculaMulta_erro_id_aluguel_inexistente": teste_12_calculaMulta_erro_id_aluguel_inexistente,
    "teste_14_calculaMulta_sem_multa": teste_14_calculaMulta_sem_multa,
    "teste_15_calculaMulta_retorna_multa": teste_15_calculaMulta_retorna_multa,
    "teste_16_devolveVeiculo_erro_id_aluguel_inexistente": teste_16_devolveVeiculo_erro_id_aluguel_inexistente,
    "teste_18_devolveVeiculo_cpf_diferente": teste_18_devolveVeiculo_cpf_diferente,
    "teste_22_geraComprovante_erro_id_aluguel_inexistente": teste_22_geraComprovante_erro_id_aluguel_inexistente,
    "teste_24_geraComprovante_gera_comprovante": teste_24_geraComprovante_gera_comprovante
})

unittest.main()
