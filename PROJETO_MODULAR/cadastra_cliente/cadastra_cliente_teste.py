import unittest
from datetime import datetime
from cadastra_cliente.cadastra_cliente import *
carregar_clientes("base/testes/clientes_testes.json")

def test_01_validar_cpf_menos_digitos(self):
    print("Caso de teste 1 - Tenta validar um CPF com uma quantidade de dígitos < 11. Retorna -1, não validando o CPF")

    resultado_obtido = validar_cpf("123456789")
    self.assertEqual(resultado_obtido, -1)

def test_02_validar_cpf_nao_string(self):
    print("Caso de teste 2 - Tenta validar um CPF que não é uma string. Retorna -2, não validando o CPF")
    
    resultado_obtido = validar_cpf(12345678900)
    self.assertEqual(resultado_obtido, -2)

def test_03_validar_cpf_todos_iguais(self):
    print("Caso de teste 3 - Tenta validar um CPF com todos os dígitos iguais. Retorna -5, não validando o CPF")

    resultado_obtido = validar_cpf("11111111111")
    self.assertEqual(resultado_obtido, -5)

def test_04_validar_cpf_digito1_invalido(self):
    print("Caso de teste 4 - Tenta validar um CPF no qual o primeiro dígito verificador é inválido. Retorna -3, não validando o CPF")

    resultado_obtido = validar_cpf("52998224735")
    self.assertEqual(resultado_obtido, -3)

def test_05_validar_cpf_digito2_invalido(self):
    print("Caso de teste 5 - Tenta validar um CPF quer tem o segundo dígito verificador inválido. Retorna -4, não validando o CPF")
    
    resultado_obtido = validar_cpf("52998224726")
    self.assertEqual(resultado_obtido, -4)

def test_06_validar_cpf_valido(self):
    print("Caso de teste 6 - CPF passado como parâmetro é um CPF válido. Retorna 0, validando o CPF")

    resultado_obtido = validar_cpf("52998224725")
    self.assertEqual(resultado_obtido, 0) 


def test_07_verifica_idade_menor(self):
    print("Caso de teste 7 - Verifica que a idade passada como parâmetro é de uma pessoa com menos de 18 anos. Retorna False")

    hoje = datetime.today()
    ano = hoje.year - 17
    data = hoje.replace(year=ano).strftime("%d/%m/%y")

    print(f"Data de nascimento para teste: {data}")
    resultado_obtido = verifica_idade(data)
    self.assertEqual(resultado_obtido, False)

def test_08_verifica_idade_formato_invalido(self):
    print("Caso de teste  8 - Verifica que a idade passada como parâmetro não está no formato adequado. Retorna False")

    resultado_obtido = verifica_idade("31-12-2000")
    self.assertEqual(resultado_obtido, False)

def test_09_verifica_idade_maior(self):
    print("Caso de teste 9 - Verifica que a data passada corresponde a data de uma pessoa maior de idade. Retorna True")

    resultado_obtido = verifica_idade("01/01/2000")
    self.assertEqual(resultado_obtido, True)  # Ano 2000

def test_10_cadastrar_cliente_sucesso(self):
    print("Caso de teste 10 - Cadastro de cliente com sucesso. Retorna 0")
    novo_cliente = {
        "cpf": "08079377200",
        "nome": "João da Silva",
        "telefone": "99999-9999",
        "email": "joao@email.com",
        "endereco": "Rua A",
        "cnh": "12345678900",
        "data_nascimento": "01/01/2000"
    }

    resultado_obtido = cadastrar_cliente(novo_cliente)
    self.assertEqual(resultado_obtido, 0)  # Cadastro bem-sucedido 


def test_11_cadastrar_cliente_cpf_invalido(self):
    print("Caso de teste 11 - Cadastro de cliente com CPF inválido. Retorna 1")
    novo_cliente = {
        "cpf": "11111111111",
        "nome": "Fulano",
        "telefone": "99999-9999",
        "email": "fulano@gmail.com",
        "endereco": "Rua do Fulano",
        "cnh": "12345678900",
        "data_nascimento": "01/01/2000"
    }
    resultado_obtido = cadastrar_cliente(novo_cliente)
    self.assertEqual(resultado_obtido, 1) 

def test_12_cadastrar_cliente_ja_existe(self):
    print("Caso de teste 12 - Cadastro de cliente com CPF já existente. Retorna 2")
    novo_cliente = {
        "cpf": "07963001783",
        "nome": "João da Silva",
        "telefone": "99999-9999",
        "email": "joao@email.com",
        "endereco": "Rua A",
        "cnh": "12345678900",
        "data_nascimento": "01/01/2000"
    }
    resultado_obtido = cadastrar_cliente(novo_cliente) # Já está na lista
    self.assertEqual(resultado_obtido, 2)  # CPF já cadastrado

def test_13_usuario_existe_true(self):
    print("Caso de teste 13 - Verifica que o CPF passado como parâmetro já existe na lista de clientes. Retorna True")

    resultado_obtido = usuario_existe("07963001783")
    self.assertEqual(resultado_obtido, True)

def test_14_usuario_existe_false(self):
    print("Caso de teste 14 - Verifica que o CPF passado como parâmetro não existe na lista de clientes. Retorna False")
    
    resultado_obtido = usuario_existe("00000000000") 
    self.assertEqual(resultado_obtido, False)

def test_15_atualizar_cliente_sucesso(self):
    print("Caso de teste 15 - Atualiza o telefone do cliente com sucesso. Retorna True")
    novos_dados = {"telefone": "88888-8888"}
    resultado_obtido = atualizar_cliente("07963001783", novos_dados)
    self.assertEqual(resultado_obtido, True)  

def test_16_atualizar_cliente_nao_encontrado(self):
    print("Caso de teste 16- Atualiza o telefone do cliente  que não existe. Retorna False")
    novos_dados = {"telefone": "88888-8888"}
    resultado_obtido = atualizar_cliente("35809979718", novos_dados)
    self.assertEqual(resultado_obtido, False)  


def test_17_exibir_cliente_encontrado(self):
    print("Caso de teste 17 - Acha o cliente do CPF passado como parâmetro. Retorna o cliente")

    cliente = exibir_cliente("12345678901")
    assert cliente["nome"] == "João da Silva"

def test_18_exibir_cliente_nao_encontrado(self):
    print("Caso de teste 18 - Não acha o cliente do CPF passado como parâmetro. Retorna um dicionário vazio")

    resultado_obtido = exibir_cliente("00000000000")
    self.assertEqual(resultado_obtido, {})

def test_19_excluir_cliente_encontrado(self):
    print("Caso de teste 19 - Exclui um cliente que existe. Retorna True")
    
    resultado_obtido = excluir_cliente("12201581789")
    self.assertEqual(resultado_obtido, True)

def test_20_excluir_cliente_nao_encontrado(self):
    print("Caso de teste 20 - Tenta excluir um cliente que não existe. Retorna False")

    resultado_obtido = excluir_cliente("00000000000")
    self.assertEqual(resultado_obtido, False)

def teste_21_carregaOK(self):
    print("Caso de teste 21 ")
    retorno = carregar_clientes(caminho="base/testes/clientes_testes.json")   
    self.assertEqual(retorno, 0)
def teste_22_carregaInvalido(self):
    print("Caso de teste 22")
    retorno = carregar_clientes("base/testes/cadastra_cliente_ERRO.json")#ja tinha criado no base no git mas aq nao tem pq nao fez pull
    self.assertEqual(retorno, -1)
def teste_23_carregaInexistente(self):
    print("Caso de teste 23")
    retorno = carregar_clientes("cadastra_cliente_INEXISTENTE.json")
    self.assertEqual(retorno, -2)

def teste_24_atualizaOK(self):
    print("Caso de teste 24")
    self.assertEqual(salvar_clientes("base/testes/lista_vazia.json"), 0)

def teste_25_atualizaERRO(self):
    print("Caso de teste 25")
    self.assertEqual(salvar_clientes("NAOEXISTE.json"), -1)

def test_26_listar_todos_clientes_nenhum_cliente(self):
    print("Caso de teste 26 - Verifica que a lista de clientes está vazia. Retorna -1. ", end='')
    carregar_clientes("base/testes/lista_vazia.json")
    resultado_obtido = listar_todos_clientes()
    self.assertEqual(resultado_obtido, -1)
    
TestCaseDinamico = type("TestCaseDinamico", (unittest.TestCase,), {
    "test_01_validar_cpf_menos_digitos": test_01_validar_cpf_menos_digitos,
    "test_02_validar_cpf_nao_string": test_02_validar_cpf_nao_string,
    "test_03_validar_cpf_todos_iguais": test_03_validar_cpf_todos_iguais,
    "test_04_validar_cpf_digito1_invalido": test_04_validar_cpf_digito1_invalido,
    "test_05_validar_cpf_digito2_invalido": test_05_validar_cpf_digito2_invalido,
    "test_06_validar_cpf_valido": test_06_validar_cpf_valido,
    "test_07_verifica_idade_menor": test_07_verifica_idade_menor,
    "test_08_verifica_idade_formato_invalido": test_08_verifica_idade_formato_invalido,
    "test_09_verifica_idade_maior": test_09_verifica_idade_maior,
    "test_10_cadastrar_cliente_sucesso": test_10_cadastrar_cliente_sucesso,
    "test_11_cadastrar_cliente_cpf_invalido": test_11_cadastrar_cliente_cpf_invalido,
    "test_12_cadastrar_cliente_ja_existe": test_12_cadastrar_cliente_ja_existe,
    "test_13_usuario_existe_true": test_13_usuario_existe_true,
    "test_14_usuario_existe_false": test_14_usuario_existe_false,
    "test_15_atualizar_cliente_sucesso": test_15_atualizar_cliente_sucesso,
    "test_16_atualizar_cliente_nao_encontrado": test_16_atualizar_cliente_nao_encontrado,
    "test_17_exibir_cliente_encontrado": test_17_exibir_cliente_encontrado,
    "test_18_exibir_cliente_nao_encontrado": test_18_exibir_cliente_nao_encontrado,
    "test_19_excluir_cliente_encontrado": test_19_excluir_cliente_encontrado,
    "test_20_excluir_cliente_nao_encontrado": test_20_excluir_cliente_nao_encontrado,
    "teste_21_carregaOK": teste_21_carregaOK,
    "teste_22_carregaInvalido": teste_22_carregaInvalido,
    "teste_23_carregaInexistente": teste_23_carregaInexistente,
    "teste_24_atualizaOK": teste_24_atualizaOK,
    "teste_25_atualizaERRO": teste_25_atualizaERRO,
    "test_26_listar_todos_clientes_nenhum_cliente": test_26_listar_todos_clientes_nenhum_cliente
})

unittest.main()
