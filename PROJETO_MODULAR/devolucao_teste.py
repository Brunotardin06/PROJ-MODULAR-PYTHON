import unittest
from datetime import datetime
import cadastra_cliente as clientes  # Substitua pelo nome correto do seu módulo

# --- SETUP INICIAL ---
def setup_inicial():
    clientes.clientes.clear()

# --- FUNÇÕES DE TESTE (sem classe) ---

def teste_01_validar_cpf_valido(self):
    assert clientes.validar_cpf("529.982.247-25") == 0

def teste_02_validar_cpf_menos_digitos(self):
    assert clientes.validar_cpf("123456789") == -1

def teste_03_validar_cpf_nao_string(self):
    assert clientes.validar_cpf(12345678900) == -2

def teste_04_validar_cpf_todos_iguais(self):
    assert clientes.validar_cpf("111.111.111-11") == -5

def teste_05_validar_cpf_digito1_invalido(self):
    assert clientes.validar_cpf("529.982.247-35") == -3

def teste_06_validar_cpf_digito2_invalido(self):
    assert clientes.validar_cpf("529.982.247-26") == -4

def teste_07_verifica_idade_maior(self):
    assert clientes.verifica_idade("01/01/00") is True

def teste_08_verifica_idade_menor(self):
    hoje = datetime.today()
    ano = hoje.year - 17
    data = hoje.replace(year=ano).strftime("%d/%m/%y")
    assert clientes.verifica_idade(data) is False

def teste_09_verifica_idade_formato_invalido(self):
    assert clientes.verifica_idade("31-12-2000") is False

def teste_10_cadastrar_cliente_sucesso(self):
    setup_inicial()
    novo_cliente = {
        "cpf": "529.982.247-25",
        "nome": "João da Silva",
        "telefone": "99999-9999",
        "email": "joao@email.com",
        "endereco": "Rua A",
        "cnh": "12345678900",
        "data_nascimento": "01/01/00"
    }
    assert clientes.cadastrar_cliente(novo_cliente) == 0
    assert len(clientes.clientes) == 1

def teste_11_cadastrar_cliente_cpf_invalido(self):
    setup_inicial()
    cliente = {
        "cpf": "123.456.789-00",
        "nome": "Fulano",
        "telefone": "",
        "email": "",
        "endereco": "",
        "cnh": "",
        "data_nascimento": "01/01/00"
    }
    assert clientes.cadastrar_cliente(cliente) == 1

def teste_12_cadastrar_cliente_ja_existe(self):
    cliente = {
        "cpf": "529.982.247-25",
        "nome": "João da Silva",
        "telefone": "99999-9999",
        "email": "joao@email.com",
        "endereco": "Rua A",
        "cnh": "12345678900",
        "data_nascimento": "01/01/00"
    }
    assert clientes.cadastrar_cliente(cliente) == 2

def teste_13_usuario_existe_true(self):
    assert clientes.usuario_existe("52998224725") is True

def teste_14_usuario_existe_false(self):
    assert clientes.usuario_existe("00000000000") is False

def teste_15_atualizar_cliente_sucesso(self):
    novos_dados = {"telefone": "88888-8888"}
    assert clientes.atualizar_cliente("52998224725", novos_dados) is True
    assert clientes.clientes[0]["telefone"] == "88888-8888"

def teste_16_atualizar_cliente_nao_encontrado(self):
    assert clientes.atualizar_cliente("00000000000", {"nome": "Novo"}) is False

def teste_17_exibir_cliente_encontrado(self):
    cliente = clientes.exibir_cliente("52998224725")
    assert cliente["nome"] == "João da Silva"

def teste_18_exibir_cliente_nao_encontrado(self):
    assert clientes.exibir_cliente("00000000000") == {}

def teste_19_excluir_cliente_encontrado(self):
    assert clientes.excluir_cliente("52998224725") is True
    assert len(clientes.clientes) == 0

def teste_20_excluir_cliente_nao_encontrado(self):
    assert clientes.excluir_cliente("00000000000") is False

# --- REGISTRO DOS TESTES ---

TestCaseDinamico = type(
    'TestCaseDinamico',
    (unittest.TestCase,),
    {
        'test_01_validar_cpf_valido': teste_01_validar_cpf_valido,
        'test_02_validar_cpf_menos_digitos': teste_02_validar_cpf_menos_digitos,
        'test_03_validar_cpf_nao_string': teste_03_validar_cpf_nao_string,
        'test_04_validar_cpf_todos_iguais': teste_04_validar_cpf_todos_iguais,
        'test_05_validar_cpf_digito1_invalido': teste_05_validar_cpf_digito1_invalido,
        'test_06_validar_cpf_digito2_invalido': teste_06_validar_cpf_digito2_invalido,
        'test_07_verifica_idade_maior': teste_07_verifica_idade_maior,
        'test_08_verifica_idade_menor': teste_08_verifica_idade_menor,
        'test_09_verifica_idade_formato_invalido': teste_09_verifica_idade_formato_invalido,
        'test_10_cadastrar_cliente_sucesso': teste_10_cadastrar_cliente_sucesso,
        'test_11_cadastrar_cliente_cpf_invalido': teste_11_cadastrar_cliente_cpf_invalido,
        'test_12_cadastrar_cliente_ja_existe': teste_12_cadastrar_cliente_ja_existe,
        'test_13_usuario_existe_true': teste_13_usuario_existe_true,
        'test_14_usuario_existe_false': teste_14_usuario_existe_false,
        'test_15_atualizar_cliente_sucesso': teste_15_atualizar_cliente_sucesso,
        'test_16_atualizar_cliente_nao_encontrado': teste_16_atualizar_cliente_nao_encontrado,
        'test_17_exibir_cliente_encontrado': teste_17_exibir_cliente_encontrado,
        'test_18_exibir_cliente_nao_encontrado': teste_18_exibir_cliente_nao_encontrado,
        'test_19_excluir_cliente_encontrado': teste_19_excluir_cliente_encontrado,
        'test_20_excluir_cliente_nao_encontrado': teste_20_excluir_cliente_nao_encontrado,
    }
)

# --- EXECUÇÃO DOS TESTES ---
if __name__ == "__main__":
    unittest.main()
