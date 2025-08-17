import unittest
import os
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from carro.carro import (
    carregar_carros_de_json,
    calculaValorAluguel,
    verificaExistenciaVeiculo,
    alterar_disponibilidade,
    imprimir_carros_disponiveis,
    atualizar_json_carros
)


         # pasta do arquivo de teste
ARQUIVO ="carro/carros2_testes.json"   # JSON ao lado do teste
carregar_carros_de_json(ARQUIVO)


def teste_01_valor_aluguel_ok(self):
    print("Caso de teste 1 - Calcula valor do aluguel quando o carro existe")
    resultado = calculaValorAluguel(3, 1)           # 3 × 85 = 255
    self.assertEqual(resultado, 255.0)

def teste_02_valor_aluguel_id_invalido(self):
    print("Caso de teste 2 - Calcula valor do aluguel com id inexistente")
    resultado = calculaValorAluguel(3, 999)
    self.assertEqual(resultado, -1)

# ---------------- verificaExistenciaVeiculo ----------------
def teste_03_verifica_disponivel(self):
    print("Caso de teste 3 - Veículo existe e está disponível")
    self.assertEqual(verificaExistenciaVeiculo(1), 0)

def teste_04_verifica_indisponivel(self):
    print("Caso de teste 4 - Veículo existe mas está indisponível")
    self.assertEqual(verificaExistenciaVeiculo(7), -1)

def teste_05_verifica_nao_existe(self):
    print("Caso de teste 5 - Veículo não existe na base")
    self.assertEqual(verificaExistenciaVeiculo(999), -2)

# ---------------- alterar_disponibilidade ----------------
def teste_06_alterar_ok(self):
    print("Caso de teste 6 - Alterna disponibilidade de um carro válido")
    self.assertEqual(alterar_disponibilidade(1), 0)     # True → False
    self.assertEqual(verificaExistenciaVeiculo(1), -1)
    self.assertEqual(alterar_disponibilidade(1), 0)     # False → True (restaura)
    self.assertEqual(verificaExistenciaVeiculo(1), 0)

def teste_07_alterar_id_invalido(self):
    print("Caso de teste 7 - Tenta alternar disponibilidade de id inexistente")
    self.assertEqual(alterar_disponibilidade(999), -1)

# ---------------- imprimir_carros_disponiveis ----------------
def teste_08_imprimir_com_disponiveis(self):
    print("Caso de teste 8 - tem carros disponíveis retorno 0")
    # Garante que não há carros disponíveis
    if verificaExistenciaVeiculo(1)==-1: # carro ta indisponível
        alterar_disponibilidade(1)  #carro 1 fica disponível
    if verificaExistenciaVeiculo(7)==-1:
        alterar_disponibilidade(7)  #carro 7 fica disponível
    if verificaExistenciaVeiculo(8) == -1:  # <<< faltava esse
        alterar_disponibilidade(8)      #carro 8 fica disponível  
    retorno = imprimir_carros_disponiveis()
    self.assertEqual(retorno, 0)  # Deve imprimir os carros disponíveis

def teste_09_imprimir_sem_disponiveis(self):
    print("Caso de teste 9 - não tem carros disponíveis retorno -1")
    # Garante que não há carros disponíveis
    if verificaExistenciaVeiculo(1)==0: # carro ta disponível
        alterar_disponibilidade(1)  #carro 1 fica indisponível
    if verificaExistenciaVeiculo(7)==0:
        alterar_disponibilidade(7)  #carro 7 fica indisponível
    if verificaExistenciaVeiculo(8) == 0:  #  faltava esse
        alterar_disponibilidade(8)      
    retorno = imprimir_carros_disponiveis()
    self.assertEqual(retorno, -1)  # Deve retornar -1 pois não tem carros disponíveis
def teste_carregaok(self):
    print("Caso de teste 10 - Carrega carros do JSON")
    # Verifica se a lista de carros foi carregada corretamente
    self.assertEqual(carregar_carros_de_json("carro/carros2_testes.json"), 0)

def teste_ERRADO(self):
    print("Caso de teste 11 - Carrega carros do JSON")
    # Verifica se a lista de carros foi carregada corretamente
    self.assertEqual(carregar_carros_de_json("carro/carros_com_ERRO.json"), -1)

def teste_arquivo_inexistente(self):
    print("Caso de teste 12 - Carrega carros do JSON")
    # Verifica se a lista de carros foi carregada corretamente
    self.assertEqual(carregar_carros_de_json("arquivo_inexistente.json"), -2)

def teste_atualiza(self):
    print("Caso de teste 13 - Atualiza carros no JSON")
    # Verifica se a lista de carros foi atualizada corretamente
    self.assertEqual(atualizar_json_carros("carro/carros_atualiza_teste.json"), 0)
def teste_atualiza_erro(self):
    print("Caso de teste 14 - Atualiza carros no JSON com erro")

    # Garante que o arquivo realmente NÃO exista
    caminho = "carros_atualiza_teste_erro.json"
    if os.path.exists(caminho):
        os.remove(caminho)

    # Agora chama a função e testa retorno -1
    self.assertEqual(atualizar_json_carros(caminho), -1)

TestesCarros = type(
    "TestesCarros",
    (unittest.TestCase,),
    {nome: obj for nome, obj in globals().items() if nome.startswith("teste_")}
)

if __name__ == "__main__":
    unittest.main(verbosity=2)
