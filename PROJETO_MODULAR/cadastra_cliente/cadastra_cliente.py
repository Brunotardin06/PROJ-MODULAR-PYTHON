
from datetime import datetime
import json
import os
from pathlib import Path
# Caminho para o arquivo JSON que armazenará os dados dos clientes
ARQUIVO_CLIENTES = "base/clientes.json"

clientes = []

"""
Estrutura de dados para o cadastro de clientes:

cliente = {
    "cpf": "",
	"nome": "",
	"telefone": "",
	"email": "",
	"endereco": "",
	"cnh": "",
	"data_nascimento": ""   
}
"""

def carregar_clientes(caminho: str ="base/clientes.json"):
    """
    Nome: carregar_clientes

    Objetivo: Carregar os dados de clientes salvos em arquivo e armazenar na lista global `clientes`.

    Acoplamento:
        Parâmetros: Nenhum.
        Retorno: Nenhum.

    Condições de Acoplamento: A função deve ter acesso ao caminho do arquivo definido pela constante ARQUIVO_CLIENTES.

    Descrição:
        A função verifica se o arquivo de clientes existe.
        Caso exista, abre e carrega os dados com json.load.
        Em seguida, converte cada entrada do dicionário para a estrutura de cliente
        e adiciona à lista global `clientes`.

    Hipóteses:
        O arquivo, se existir, está bem formatado em JSON e com estrutura esperada.

    Restrições:
        - A variável global `clientes` deve estar definida no escopo.

    Pseudoinstruções:
        - Verifica se o arquivo ARQUIVO_CLIENTES existe
        - Se não existir, não faz nada
        - Se existir:
            - Lê os dados do JSON
            - Para cada cliente, monta um dicionário com campos padrão e adiciona à lista `clientes`
    """
    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            clientes.clear()  # Limpa a lista de clientes antes de atualizar
            clientes.extend(json.load(arquivo))  # Carrega os clientes do arquivo JSON
            print("Seibel")
            return 0
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar o arquivo JSON: {e}")
        return -1
    except IOError as e:
        print(f"Erro ao ler o arquivo: {e}")
    return -2

def salvar_clientes(caminho: str = ARQUIVO_CLIENTES):
    """
    Nome: salvar_clientes

    Objetivo: Salvar os dados de clientes no arquivo JSON.

    Acoplamento:
        Parâmetros: clientes - dicionário contendo os dados de clientes.
        Retorno: Nenhum.

    Condições de Acoplamento: A função depende do caminho de arquivo ARQUIVO_CLIENTES para persistência dos dados.

    Descrição:
        A função sobrescreve o conteúdo do arquivo com os dados atuais do dicionário de clientes, formatado com indentação.

    Hipóteses: O dicionário de entrada está corretamente estruturado.
    Restrições: -
    """
    caminho = Path(caminho)
    if not caminho.is_file():
        print("Arquivo não encontrado — operação cancelada.")
        return -1

    try:
        with caminho.open("w", encoding="utf-8") as f:
            json.dump((clientes), f, ensure_ascii=False, indent=4)
        return 0
    except IOError as e:
        print(f"Erro ao escrever no arquivo: {e}")
        return -1


def validar_cpf(cpf: str) -> int:
    """
    Nome: validar_cpf

    Objetivo: Validar um CPF segundo as regras oficiais.

    Acoplamento:
        Parâmetros: cpf - string contendo o número do CPF.
        Retorno: 
            0 se válido;
            -1 se tiver menos de 11 dígitos;
            -2 se não for uma string;
            -3 se o primeiro dígito verificador estiver incorreto;
            -4 se o segundo dígito verificador estiver incorreto;
            -5 se todos os dígitos forem iguais.

    Condições de Acoplamento: O parâmetro deve ser uma string com números válidos.

    Descrição:
        A função remove caracteres não numéricos do CPF.
        Verifica o tamanho, se os dígitos são todos iguais e se os dígitos verificadores estão corretos.

    Hipóteses: A entrada contém apenas números e possivelmente separadores ('.', '-').
    Restrições: CPF deve conter exatamente 11 dígitos numéricos.
    """
    # Primeiro, verificamos se o CPF é uma string. Caso contrário, retornamos -2.
    if not isinstance(cpf, str):
        return -2

    # Em seguida, removemos caracteres como pontos e traços, caso existam
    cpf = ''.join(filter(str.isdigit, cpf))

    # Agora, verificamos se o CPF tem exatamente 11 dígitos. Se não tiver, retornamos -1.
    if len(cpf) != 11:
        return -1

    # Verificamos se todos os dígitos são iguais (como "11111111111"). Se forem, retornamos -5.
    if cpf == cpf[0] * 11:
        return -5

    soma1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    resto1 = soma1 % 11
    digito1 = 0 if resto1 < 2 else 11 - resto1

    if int(cpf[9]) != digito1:
        return -3

    # Segundo dígito verificador
    soma2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    resto2 = soma2 % 11
    digito2 = 0 if resto2 < 2 else 11 - resto2

    if int(cpf[10]) != digito2:
        return -4
    

    # Se todas as verificações foram bem-sucedidas, retornamos 0 indicando que o CPF é válido.
    return 0


def usuario_existe(cpf: str) -> bool:
    """
    Nome: usuario_existe

    Objetivo: Verificar se um cliente com o CPF informado já está cadastrado no sistema.

    Acoplamento:
        Parâmetros: cpf - string com CPF do cliente a ser verificado.
        Retorno: True se o cliente já estiver na lista `clientes`, False caso contrário.

    Condições de Acoplamento: A variável global `clientes` deve estar carregada previamente.

    Descrição:
        A função percorre a lista `clientes` procurando um dicionário cujo campo "cpf"
        seja igual ao CPF fornecido.

    Hipóteses: O CPF está no formato válido.
    Restrições: A variável global `clientes` deve estar definida e atualizada.
    """
    global clientes

    #checa se, para cada cliente, seu cpf é o cpf passado como parâmetro
    for cliente in clientes:
        if cliente["cpf"] == cpf:
            return True

    return False


def verifica_idade(data_nascimento: str) -> bool:
    """
    Nome: verifica_idade

    Objetivo: Verificar se uma pessoa tem 18 anos ou mais.

    Acoplamento:
        Parâmetros: data_nascimento - string no formato 'dd/mm/aaaa'.
        Retorno: True se maior de idade, False caso contrário ou se o formato for inválido.

    Condições de Acoplamento: A string da data deve estar no formato correto.

    Descrição:
        A função converte a data para datetime e calcula a idade atual com base na data atual.
        Se for menor de 18 anos ou houver erro na conversão, retorna False.

    Hipóteses: O sistema está usando o fuso horário local e a data atual é precisa.
    Restrições: A data deve estar no formato 'dd/mm/aa'.
    """
    # Primeiro, tentamos converter a string da data de nascimento no formato esperado (dd/mm/aa).
    try:
        nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
    except ValueError:
        return False  # Se a conversão falhar, significa que o formato está errado ou inválido.

    # Pegamos a data atual para comparar com a data de nascimento.
    hoje = datetime.today()

    # Calculamos a idade considerando ano, mês e dia. Subtrai o ano atual menos o ano de nascimento,
    # e ajusta se ainda não fez aniversário neste ano.
    idade = hoje.year - nascimento.year - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))

    # Se a idade for menor que 18 anos, retornamos False.
    if idade < 18:
        return False

    # Caso contrário, retornamos True, indicando que a pessoa é maior de idade.
    return True


def cadastrar_cliente(dados: dict) -> int:
    """
    Nome: cadastrar_cliente

    Objetivo: Cadastrar um novo cliente na lista global `clientes`.

    Acoplamento:
        Parâmetros:
            cpf - string do CPF do cliente.
            dados - dicionário com os dados do cliente.
        Retorno:
            0 se o cadastro foi realizado com sucesso;
            1 se o CPF é inválido;
            2 se o CPF já está cadastrado.

    Condições de Acoplamento: O CPF deve ser válido e não pode já estar cadastrado.

    Descrição:
        A função valida o CPF informado e verifica se ele já consta na lista `clientes`.
        Se o CPF for válido e não estiver em uso, adiciona o novo cliente à lista.

    Hipóteses: Os dados fornecidos estão corretamente estruturados.
    Restrições: A variável global `clientes` deve estar carregada previamente por `carregar_clientes`.
    """
    global clientes

    cpf = dados.get("cpf", "")
    cpf_formatado = ''.join(filter(str.isdigit, cpf))

    if validar_cpf(cpf_formatado) != 0:
        return 1

    if usuario_existe(cpf_formatado):
        return 2

    # Garante que todos os campos estejam completos e o CPF esteja formatado
    dados_completos = {
        "cpf": cpf_formatado,
        "nome": dados.get("nome", ""),
        "telefone": dados.get("telefone", ""),
        "email": dados.get("email", ""),
        "endereco": dados.get("endereco", ""),
        "cnh": dados.get("cnh", ""),
        "data_nascimento": dados.get("data_nascimento", "")
    }

    clientes.append(dados_completos)

    return 0


def atualizar_cliente(cpf: str, novos_dados: dict) -> bool:
    """
    Nome: atualizar_cliente

    Objetivo: Atualizar os dados de um cliente existente na lista `clientes`.

    Acoplamento:
        Parâmetros:
            cpf - string com CPF do cliente.
            novos_dados - dicionário com os dados atualizados.
        Retorno: True se a atualização for feita, False caso o CPF não exista.

    Condições de Acoplamento: O cliente já deve estar cadastrado.

    Descrição:
        A função percorre a lista `clientes` e procura pelo CPF.
        Se encontrado, atualiza os campos existentes com os dados fornecidos.

    Hipóteses: Os novos dados são válidos e compatíveis com o formato existente.
    Restrições: A variável global `clientes` deve estar carregada previamente.
    """
    global clientes

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            cliente.update(novos_dados)
            return True

    return False


def exibir_cliente(cpf: str) -> dict:
    """
    Nome: exibir_cliente

    Objetivo: Retornar os dados de um cliente a partir do CPF.

    Acoplamento:
        Parâmetros: cpf - string com CPF do cliente.
        Retorno: Dicionário com os dados do cliente ou dicionário vazio se não encontrado.

    Condições de Acoplamento: O CPF deve estar cadastrado para retornar dados.

    Descrição:
        A função percorre a lista `clientes` procurando o CPF informado.
        Se encontrado, retorna o dicionário correspondente.

    Hipóteses: A lista `clientes` foi previamente carregada.
    Restrições: A variável global `clientes` deve estar definida.
    """
    global clientes

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            return cliente

    return {}


def excluir_cliente(cpf: str) -> bool:
    """
    Nome: excluir_cliente

    Objetivo: Remover um cliente da lista `clientes`.

    Acoplamento:
        Parâmetros: cpf - string com CPF do cliente.
        Retorno: True se o cliente foi removido, False caso não exista.

    Condições de Acoplamento: O CPF informado deve existir na lista.

    Descrição:
        A função procura o cliente na lista `clientes` pelo CPF.
        Se encontrado, remove o cliente da lista.

    Hipóteses: O CPF está corretamente formatado.
    Restrições: A variável global `clientes` deve estar definida e carregada.
    """
    global clientes

    for i, cliente in enumerate(clientes):
        if cliente["cpf"] == cpf:
            del clientes[i]
            return True

    return False


def listar_todos_clientes() -> None:
    """ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: listar_todos_clientes()

    B) OBJETIVO:
    Exibir todos os clientes cadastrados na lista global clientes, com seus principais dados (CPF, nome, telefone, e-mail, endereço, CNH e data de nascimento).

    C) ACOPLAMENTO:
    Nenhum parâmetro de entrada.

    RETORNO:
    Nenhum (função do tipo None), porém realiza saídas na tela via print().

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    Nenhuma. A função não recebe parâmetros.

    Assertiva(s) de saída:
    A função apenas exibe os dados no terminal. Não retorna valores.

    E) DESCRIÇÃO:
    Passo 1: Verificar se a lista global clientes está vazia.
    Passo 2: Se estiver vazia, exibir a mensagem "Nenhum cliente cadastrado." e encerrar a função.
    Passo 3: Se houver clientes, percorrer a lista usando um loop.
    Passo 4: Para cada cliente, exibir os seguintes campos: CPF, nome, telefone, e-mail, endereço, CNH e data de nascimento.
    Passo 5: Imprimir uma separação visual (ex: uma linha de traços) após cada cliente.

    F) HIPÓTESES:
    Existe uma lista global chamada clientes.
    Cada cliente é representado por um dicionário com, no mínimo, os campos: cpf, nome, telefone, email, endereco, cnh e data_nascimento.

    G) RESTRIÇÕES:
    Foco em uso via command line.
    Sem persistência em banco de dados.
    A função apenas exibe informações; não faz retorno de dados estruturados.


    """
    """
    Exibe todos os clientes cadastrados na lista global `clientes`.
    """
    global clientes

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return -1

    for i, cliente in enumerate(clientes, start=1):
        print(f"Cliente #{i}:")
        print(f"  CPF: {cliente.get('cpf', '')}")
        print(f"  Nome: {cliente.get('nome', '')}")
        print(f"  Telefone: {cliente.get('telefone', '')}")
        print(f"  Email: {cliente.get('email', '')}")
        print(f"  Endereço: {cliente.get('endereco', '')}")
        print(f"  CNH: {cliente.get('cnh', '')}")
        print(f"  Data de Nascimento: {cliente.get('data_nascimento', '')}")
        print("-" * 30)

    return 0