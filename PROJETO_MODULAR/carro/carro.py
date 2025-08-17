import json
import os
from pathlib import Path

__all__ = ['calculaValorAluguel', 
           'verificaExistenciaVeiculo',
           'alterar_disponibilidade',
           'atualizar_json_carros',
           'carregar_carros_de_json',
           'imprimir_carros_disponiveis',
           'atualizar_json_carros'
]

ARQUIVO_CARROS = "base/carros.json"
#! VER COM O FLAVO ONDE USAR O ALL!!


"""
Estrutura de dados para o carro:
Carros = {
	“marca”:””,
	"modelo": "",
	"ano": "",
	"preco_diario": "",
	"id_Veiculo": "",
    "disponibilidade":  True/False
}

"""
import json

# lista global
carros: list[dict] = []

def carregar_carros_de_json(caminho: str = 'base/carros.json'):
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: carregar_carros_de_json()
    
    B) OBJETIVO:
    Carregar a lista de carros a partir de um arquivo JSON e preencher a lista global carros. Se o arquivo 
    não existir ou ocorrer erro de leitura, a lista ficará vazia ou será exibida uma mensagem de erro.

    C) ACOPLAMENTO:
    PARÂMETRO 1: caminho (string)
    Caminho do arquivo JSON que contém os dados dos carros.

    RETORNO 1: 0
    Se a leitura e o carregamento forem feitos com sucesso.

    RETORNO 2: -1
    Se ocorrer um erro de decodificação do JSON (formato inválido).

    RETORNO 3: -2
    Se ocorrer um erro de leitura do arquivo (exemplo: arquivo não encontrado ou problemas de permissão).

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O parâmetro caminho é uma string válida que representa o caminho para um arquivo JSON.

    Assertiva(s) de saída:
    Retorno numérico inteiro: 0 (sucesso), -1 (erro de JSON), -2 (erro de leitura).

    E) DESCRIÇÃO:

    Passo 1: Tentar abrir o arquivo indicado pelo parâmetro caminho em modo leitura, com codificação UTF-8.
    Passo 2: Se conseguir abrir o arquivo, limpar a lista global carros.
    Passo 3: Ler os dados do arquivo JSON e adicionar os dicionários à lista carros.
    Passo 4: Se a leitura e decodificação forem bem-sucedidas, retornar 0.
    Passo 5: Se ocorrer erro de decodificação JSON, exibir uma mensagem de erro e retornar -1.
    Passo 6: Se ocorrer erro de leitura (arquivo inexistente ou outro problema de I/O), exibir uma mensagem de erro e retornar -2.

    F) HIPÓTESES:
    Existe uma lista global chamada carros.
    O arquivo JSON contém uma lista de dicionários, sendo cada um correspondente a um carro.
    Cada dicionário de carro contém, no mínimo, os campos necessários para o funcionamento do sistema (ex: id_carro, preco_diario, disponivel, etc.).

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência automática além do próprio JSON.
    A função não cria o arquivo caso ele não exista (não faz gravação, apenas leitura)
    
    """

    """
    Carrega a lista de dicionários de carros a partir de um JSON
    e preenche a lista global `carros`.
    Se o arquivo não existir, `carros` ficará vazia.
    """
    global carros
    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            carros.clear()  # Limpa a lista de carros antes de atualizar
            carros.extend(json.load(arquivo))  # Carrega os carros do arquivo JSON
            return 0
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar o arquivo JSON: {e}")
        return -1
    except IOError as e:
        print(f"Erro ao ler o arquivo: {e}")
    return -2


#TODO Se achar valido, fazer casos de teste aqui
def calculaValorAluguel(periodo: int, id_carro: int ):
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: calculaValorAluguel()

    B) OBJETIVO:
    Calcular o valor total de um aluguel de carro, multiplicando o período de aluguel (em dias) pelo preço 
    diário do carro identificado pelo id_carro.

    C) ACOPLAMENTO:
    PARÂMETRO 1: periodo (int)
    Número de dias que o carro será alugado.

    PARÂMETRO 2: id_carro (int)
    ID do carro a ser alugado.

    RETORNO 1: Valor total do aluguel (int)
    Se o carro for encontrado, retorna o preço total.

    RETORNO 2: -1
    Se o carro não for encontrado na lista, retorna -1 (embora a função que chama esta já deva garantir que o ID seja válido).

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O ID do carro é um número inteiro válido e o período também é um número inteiro positivo.

    Assertiva(s) de saída:
    Retorno numérico inteiro: ou o valor total do aluguel ou -1.

    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de carros.
    Passo 2: Comparar o id_carro de cada carro com o valor passado.
    Passo 3: Quando encontrar, multiplicar o preço diário pelo período.
    Passo 4: Retornar o valor encontrado.
    Passo 5: Se não encontrar, retornar -1.

    F) HIPÓTESES:
    Existe uma lista global chamada carros com pelo menos os campos: id_carro e preco_diario.
    A função que chama calculaValorAluguel() já faz a verificação da existência do carro.

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.

    """
    # Aqui não é preciso retornar em casos em que o carro não exista, pois a função de acesso verificaDisp... já garante que o id_carro é válido.
    for carro in carros:
        if carro["id_carro"] == id_carro:
            preco = carro["preco_diario"]
            return periodo * preco
    return -1 # Retorna -1 se o carro não for encontrado    
        
def verificaExistenciaVeiculo(id_carro: int):
    """
    ESPECIFICAÇÃO DE FUNÇÃO 
    A) NOME: verificaExistenciaVeiculo()

    B) OBJETIVO:
    Verificar se um veículo específico está disponível para aluguel.

    
    C) ACOPLAMENTO:
    PARÂMETRO 1: id_carro (int)
    ID do carro a ser verificado.

    RETORNO 1: 0
    Se o carro existir e estiver disponível para aluguel.

    RETORNO 2: -1
    Se o carro existir mas não estiver disponível.

    RETORNO 3: -2
    Se o carro não existir na lista.

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O ID do carro é um número inteiro.

    Assertiva(s) de saída:
    Retorno numérico inteiro: 0 (disponível), -1 (não disponível), ou -2 (não existe).

    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de carros.
    Passo 2: Comparar o id_carro.
    Passo 3: Se encontrado, verificar se o campo disponivel é True ou False.
    Passo 4: Retornar 0 se disponível, -1 se indisponível.
    Passo 5: Se não encontrar o ID, retornar -2.

    F) HIPÓTESES:
    Existe uma lista global chamada carros com os campos: id_carro e disponivel.

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.
    """
    """Verifica se o veículo está disponível para aluguel."""
    
    for carro in carros:
        if carro["id_carro"] == id_carro:            #print("Hello There!")
            if carro["disponivel"]:
                return 0
            else:
                return -1
    return -2

def alterar_disponibilidade(id_carro: int):
    """ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: alterar_disponibilidade()

    B) OBJETIVO:
    Alterar (inverter) o status de disponibilidade de um veículo específico.

    C) ACOPLAMENTO:
    PARÂMETRO 1: id_carro (int)
    ID do carro a ter sua disponibilidade alterada.

    RETORNO 1: 0
    Se o carro for encontrado e sua disponibilidade for alterada.

    RETORNO 2: -1
    Se o carro não for encontrado.

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O ID do carro é um número inteiro.

    Assertiva(s) de saída:
    Retorno numérico inteiro: 0 (alteração feita) ou -1 (carro não encontrado).

    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de carros.
    Passo 2: Localizar o carro com o ID correspondente.
    Passo 3: Inverter o valor do campo disponivel (True vira False e vice-versa).
    Passo 4: Retornar 0.
    Passo 5: Se o carro não for encontrado, retornar -1.

    F) HIPÓTESES:
    Existe uma lista global carros com os campos: id_carro e disponivel.

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.

    """
    for carro in carros:
        if carro["id_carro"] == id_carro:
            atual = carro["disponivel"]
            carro["disponivel"] = (not atual)
            return 0 #Carro encontrado
    return -1 #Carro nao encontrado

def atualizar_json_carros(caminho : str = ARQUIVO_CARROS) -> int:
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: atualizar_json_carros()
    
    B) OBJETIVO:
    Atualizar o arquivo JSON com a lista atual de carros.
    
    C) ACOPLAMENTO:
    PARÂMETRO 1: caminho (str)
    Caminho do arquivo JSON onde os dados dos carros serão salvos. Como padrão é "base/carros.json".
    RETORNO 1: 0
    Se a atualização for bem-sucedida.
    RETORNO 2: -1
    Se ocorrer um erro ao escrever no arquivo.
    
    D) CONDIÇÕES DE ACOPLAMENTO:
            
            Assertiva(s) de entrada: Campo caminho deve ser uma string representando um caminho de arquivo válido.
            Assertiva(s) de saída: Retorno numérico inteiro: 0 (sucesso) ou -1 (erro).
    E) DESCRIÇÃO:
    Passo 1: Verificar se o caminho do arquivo existe e é um arquivo válido.
    Passo 2: Tentar abrir o arquivo em modo escrita com codificação UTF-8.
    Passo 3: Se o arquivo for aberto com sucesso, escrever a lista de carros no formato JSON.
    Passo 4: Se a escrita for bem-sucedida, retornar 0.
    Passo 5: Se ocorrer um erro de escrita, exibir uma mensagem de erro e retornar -1.
    F) HIPÓTESES:
    Existe uma lista global carros que poderá ser preenchida com dicionários representando carros.
    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.
     

    """
    
    caminho = Path(caminho)
    if not caminho.is_file():
        print("Arquivo não encontrado — operação cancelada.")
        return -1

    try:
        with caminho.open("w", encoding="utf-8") as f:
            json.dump(carros, f, ensure_ascii=False, indent=4)
        return 0
    except IOError as e:
        print(f"Erro ao escrever no arquivo: {e}")
        return -1


def imprimir_carros_disponiveis():
    """ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: imprimir_carros_disponiveis()

    B) OBJETIVO:
    Exibir na tela todos os carros disponíveis para aluguel.

    C) ACOPLAMENTO:
    Nenhum parâmetro de entrada.

    RETORNO 1: 0
    Se houver pelo menos um carro disponível.

    RETORNO 2: -1
    Se não houver nenhum carro disponível.

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    Deve existir uma lista de carros que estão alugados e não alugados.

    Assertiva(s) de saída:
    Retorno numérico inteiro: 0 (há disponíveis) ou -1 (nenhum disponível).

    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de carros.
    Passo 2: Para cada carro com disponivel == True, imprimir os dados (exceto o campo disponivel).
    Passo 3: Se pelo menos um for encontrado, retornar 0.
    Passo 4: Se nenhum carro estiver disponível, exibir mensagem específica e retornar -1.

    F) HIPÓTESES:
    Existe uma lista global carros, e cada carro contém o campo disponivel.

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.


    """
    """
    Percorre a lista global 'carros' e imprime cada carro cuja
    chave 'disponibilidade' seja True, sem exibir o campo 'disponibilidade'.
    """
    header = "----- Carros Disponíveis -----"
    print(header)
    encontrou = False

    for carro in carros:
        if carro.get("disponivel") is True:
            encontrou = True
            campos = []
            for chave, valor in carro.items():
                if chave == "disponivel":
                    continue
                campos.append(f"{chave}: {valor}")
            print(campos, sep=" | ")

    if not encontrou:
        print("Nenhum carro disponível no momento.")
        return -1
    print("-" * len(header))
    return 0
