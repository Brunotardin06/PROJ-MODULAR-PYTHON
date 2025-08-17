import re #regex para verificar datas
import json
import uuid
from carro import * #TODO colocar depois so as necessarias
from cadastra_cliente import *
# from cliente import verificaClienteExistente
from pathlib import Path
from datetime import datetime

__all__ = ['simula_aluguel', 'efetua_aluguel', 'exibe_aluguel', 'verifica_aluguel_existente', 'recebe_arquivo_alugueis','atualizaJsonAluguel']



"""
Estrutura de dados para o aluguel:
aluguel = {
	“Id_aluguel”:””,
	"Data_inicio": "",
	"Data_fim": "",
	"Data_Devolução": "",
	"id_carro": "",
	"cpf_cliente": "",
	"status": "",  # 1 para ativo, 0 para finalizado
    "valor": "",  
}
"""
# ! Será que precisa usar typedef?


alugueis = []

def recebe_arquivo_alugueis(caminho: str = 'base/alugueis.json') -> int:
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: recebe_arquivo_alugueis()

    B) OBJETIVO:
    Carregar a lista de aluguéis a partir de um arquivo JSON e preencher a lista global alugueis. Caso o arquivo não exista ou ocorra erro na leitura ou no formato, o sistema exibe uma mensagem de erro e retorna um código de status.

    C) ACOPLAMENTO:
    PARÂMETRO 1: caminho (string, opcional)
    Caminho para o arquivo JSON contendo os dados de aluguéis.
    Valor padrão: 'base/alugueis.json'

    RETORNO 1: 0
    Se a leitura e o carregamento forem feitos com sucesso.

    RETORNO 2: -1
    Se ocorrer um erro de decodificação do JSON (exemplo: formato inválido).

    RETORNO 3: -2
    Se ocorrer um erro de leitura do arquivo (exemplo: arquivo inexistente ou problema de permissão).

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O parâmetro caminho, se fornecido, deve ser uma string válida representando um caminho de arquivo.

    Assertiva(s) de saída:
    Retorno numérico inteiro: 0 (sucesso), -1 (erro de JSON), -2 (erro de leitura).

    E) DESCRIÇÃO:
    Passo 1: Tentar abrir o arquivo JSON localizado no caminho especificado, utilizando codificação UTF-8.
    Passo 2: Se o arquivo for aberto com sucesso, limpar a lista global alugueis.
    Passo 3: Ler e carregar os dados do JSON, preenchendo a lista alugueis com os dicionários correspondentes.
    Passo 4: Se o carregamento for bem-sucedido, retornar 0.
    Passo 5: Se ocorrer erro de decodificação JSON, exibir uma mensagem de erro na tela e retornar -1.
    Passo 6: Se ocorrer erro de leitura (ex: arquivo não encontrado ou acesso negado), exibir uma mensagem de erro e retornar -2.

    F) HIPÓTESES:
    Existe uma lista global chamada alugueis.
    O arquivo JSON contém uma lista de dicionários, sendo cada um representando um aluguel.
    Cada dicionário de aluguel contém, no mínimo, os campos essenciais para o funcionamento do sistema (ex: id_aluguel, cpf_cliente, id_carro, data_inicio, data_fim, status, etc.).

    G) RESTRIÇÕES:
    Foco exclusivo em uso via command line.
    Sem persistência automática além do próprio arquivo JSON.
    A função não cria o arquivo se ele não existir (função apenas lê, não grava).
    """
    
    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            alugueis.clear()  # Limpa a lista de aluguéis antes de atualizar
            alugueis.extend(json.load(arquivo))  # Carrega os aluguéis do arquivo JSON
            return 0
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar o arquivo JSON: {e}")
        return -1
    except IOError as e:
        print(f"Erro ao ler o arquivo: {e}")
    return -2

#*Funções auxiliares:

def valida_data(data: str) -> bool:
    """Verifica se é uma data válida."""
    padrao = r'^\d{2}/\d{2}/\d{4}$'
    
   
    #Vamos verificar a data de fim:
    if not re.match(padrao, data):
        return -1 #data no formato inválido
    try:
        datetime.strptime(data, '%d/%m/%Y')
        return 0
    except ValueError:
        return -2 #Data inexistente
    
#*Funções de acesso:

def simula_aluguel(data_fim: str, id_carro: int) -> dict:
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: simula_aluguel()

    B) OBJETIVO:
    Simular um aluguel de carro, verificando a disponibilidade do veículo, a validade da data de término e eventuais conflitos com outros aluguéis. A função retorna um dicionário com o status da simulação e, se bem-sucedida, os detalhes do aluguel simulado.

    C) ACOPLAMENTO:
    PARÂMETRO 1: data_fim (string)
    Data de término do aluguel no formato "DD/MM/AAAA".

    PARÂMETRO 2: id_carro (inteiro)
    Identificador do carro a ser alugado.

    RETORNO 1: DICIONÁRIO INFORMANDO ERRO NO FORMATO DE DATA:
    {"status": "erro", "mensagem": "Data de fim inválida. Use o formato DD/MM/AAAA."}

    RETORNO 2: DICIONÁRIO SE A DATA NÃO EXISTIR NO CALENDÁRIO:
    {"status": "erro", "mensagem": "Data de fim inválida. Data inexistente."}

    RETORNO 3: DICIONÁRIO SE A DATA FINAL FOR ANTERIOR OU IGUAL À DATA DE INÍCIO:
    {"status": "erro", "mensagem": "Data de fim deve ser posterior a data de inicio!"}

    RETORNO 4: DICIONÁRIO SE O ID DO CARRO NAO EXISTIR:
    {"status": "erro", "mensagem": "Id não existente em nossa garagem."}

    RETORNO 5: DICIONÁRIO SE O CARRO NÃO ESTIVER DISPONIVEL:
    {"status": "erro", "mensagem": "Veículo já alugado e não devolvido."}

    RETORNO 6: DICIONÁRIO SE O CARRO TIVER CONFLITO DE DATAS COM OUTRO ALUGUEL:
    {"status": "erro", "mensagem": "Veículo não disponível nessa data."}

    RETORNO 7: DICIONÁRIO SE A SIMULAÇÃO FOR BEM-SUCEDIDA:
    {
    "status": "sucesso",
    "aluguel": {
        "id_aluguel": "",
        "data_inicio": "<data_inicio>",
        "data_fim": "<data_fim>",
        "data_devolucao": "",
        "id_carro": id_carro,
        "cpf_cliente": "",
        "valor": valor,
        "status": 1
    }
    }

    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    data_fim é uma string no formato "DD/MM/AAAA".
    id_carro é um número inteiro representando um carro existente ou não.

    Assertiva(s) de saída:
    O retorno é um dicionário com as chaves "status" e, quando for sucesso, uma chave "aluguel" contendo os detalhes simulados.


    E) DESCRIÇÃO:
    Obter a data atual como data de início do aluguel.
    Validar o formato e a existência da data de fim usando a função valida_data().
    Garantir que a data de fim seja posterior à data de início.
    Verificar a existência do veículo (verificaExistenciaVeiculo).
    Verificar se o carro está alugado e não devolvido ou se há sobreposição com outros aluguéis.
    Calcular o período do aluguel em dias.
    Calcular o valor do aluguel usando calculaValorAluguel().
    Montar o dicionário de simulação com os campos necessários (sem CPF nem ID real).
    Retornar o dicionário com status de sucesso ou erro, conforme o caso.

    F) HIPÓTESES:
    Existe uma lista global chamada carros e outra chamada alugueis.
    Existe uma função verificaExistenciaVeiculo() que valida se o carro existe e está disponível.
    Existe uma função valida_data() que verifica formato e validade de datas.
    Existe uma função calculaValorAluguel() que calcula o valor do aluguel com base no período e no carro.
    O horário atual (datetime.now()) é utilizado como data de início.

    G) RESTRIÇÕES:
    O sistema é baseado em linha de comando.
    Não há interface gráfica.
    A função não altera o estado da lista alugueis, pois é apenas uma simulação.

    """

    data_inicio_dt = datetime.now()
    
    validacao =  valida_data(data_fim)  # Verifica se a data de fim é válida
   
    #Vamos verificar a data de fim:
    if validacao == -1: #verifica se a data está no formato correto
        return {"status": "erro", "mensagem": "Data de fim inválida. Use o formato DD/MM/AAAA."}
    
    elif validacao == -2: #verifica se a data existe
        return {"status": "erro", "mensagem": "Data de fim inválida. Data inexistente."}

    #Agora que as datas estão validadas, vamos verificar se a data final é maior que a data inicial de aluguel:
    data_fim_dt = datetime.strptime(data_fim, '%d/%m/%Y')
    if data_fim_dt <= data_inicio_dt:
        return {"status": "erro", "mensagem": "Data de fim deve ser posterior a data de inicio!"}
    
    #Agora, utilizaremos a função de acesso para verificar se o veículo está disponível para aluguel na lista de carros:
    disp = verificaExistenciaVeiculo(id_carro)
    if disp == -2:
        return {"status": "erro", "mensagem": "Id não existente em nossa garagem."}
    
    elif disp == -1:
        return {"status": "erro", "mensagem": "Veículo não disponível no momento."}
    #Além disso, vamos verificar se o carro está disponível na data requerida pelo cliente na lista de alugueis:
    else:
        for aluguel in alugueis:
            if aluguel["id_carro"] == id_carro:
                inicio = datetime.strptime(aluguel["data_inicio"], '%d/%m/%Y')
                
                #TODO Se a função de toggle estiver funcionando, esse caso nunca vai acontecer. - "hipotese"
                if  aluguel["data_devolucao"] == "":  # Se o carro ainda não foi devolvido
                    return {"status": "erro", "mensagem": "Veículo já alugado e não devolvido."} 
                
                fim = datetime.strptime(aluguel["data_devolucao"], '%d/%m/%Y')
                if not (data_fim_dt < inicio or data_inicio_dt > fim): #Esse or aqui pega todos os casos em que o veículo está disponível, e o not inverte o resultado, retornando True se o veículo não estiver disponível.
                    return {"status": "erro", "mensagem": "Veículo não disponível nessa data."}

    #Caso a função passe por todos os casos acima, o veículo está disponível, e podemos simular o aluguel:
    periodo = (data_fim_dt - data_inicio_dt).days  # Calcula o período em dias
    valor = calculaValorAluguel(periodo, id_carro)  # Função hipotética para calcular o valor do aluguel

    aluguel_simulado = {
        "id_aluguel": '',    # Para simulação, não há ID de aluguel definido
        "data_inicio": datetime.strftime(data_inicio_dt, "%d/%m/%Y"),  # Formata a data de início
        "data_fim": datetime.strftime(data_fim_dt, "%d/%m/%Y"),
        "data_devolucao": '', # Para o caso de simulação, não haverá devolução
        "id_carro": id_carro,
        "cpf_cliente": '',  # Não há cpr na simulação
        "valor": valor,  # Valor do aluguel
        "status": 1,  # 1 indica que o aluguel está ativo
    }
    # print("Aluguel simulado: ", aluguel_simulado) # TODO REMOVER ESSA LINHA DE PRINT
    dict_return = {
        "status": "sucesso",
        "aluguel": aluguel_simulado}
    
    return dict_return


def efetua_aluguel(data_fim: str, id_carro: int, cpf_cliente: str, id_aluguel: int = None) -> dict:
    """
        Nome: efetua_aluguel
        
        Objetivo: Tem como objetivo efetuar o aluguel de um veículo, verificando a disponibilidade do carro e as datas fornecidas, o adicionando à lista de aluguéis. 
        
        Acoplamento:
            Parametros: 
            data_fim: Data de fim do aluguel a ser efetuado (strings no formato DD/MM/AAAA),
            id_carro: Id do carro desejado para simulação,
            cpf_cliente: é uma string com CPF do cliente que está alugando o carro,
            id_aluguel: é um inteiro opcional que representa o ID do aluguel. Caso se deseje gerar um novo ID, não é preciso passar esse parâmetro, pois a função irá gerar um ID único automaticamente.
            # ! TERMINAR
            Retorno: 
            Retorna um dicionário com o status do aluguel efetuado e os detalhes do aluguel, ou um dicionario com mensagem de erro caso haja algum problema.
             
        Condições de Acoplamento: 
        
            Assertivas de Entrada:  O id_carro e id_aluguel são inteiros válidos, data_fim é uma string, e o cpf_cliente é uma string com CPF.
            Ass. de Saída: Informa, por meio de um dicionário, dados sobre o aluguel efetuado, ou, também por meio de um dicionario, uma mensagem de erro caso não seja possível efetuar o aluguel.

        Descrição:
            A função efetua o aluguel de um veículo, verificando a disponibilidade do carro e as datas fornecidas.
            Se as datas forem válidas, o carro estiver disponível, cliente existir, e o id_aluguel não tiver sido utilizado, efetua o aluguel e retorna os detalhes do aluguel efetuado. 
            Caso contrário, retorna uma mensagem de erro apropriada. 
            Dentre os erros possíveis, se encontram todos os erros presentes em simula_aluguel, pois há um arco de função, e também erros referentes a usuário existente e aluguel existente ou não na lista de alugueis, com base no cpf e id de aluguel, respectivamente.
            
        Hipóteses: Essa função tem como premissa que id_carro é um inteiro, pois há esse tratamento no módulo principal.
        Restrições: -
        Pseudoinstruções: Comentários foram adicionados para melhor entendimento do código.
    
    """
    #TODO Fazer função de efetua_aluguel -> Faz mais sentido utilizar um arco de chamada indireto (a partir daqui chamar simula_aluguel e adicionar as informações necessárias para evitar repetição de código).

    if verifica_aluguel_existente(id_aluguel):
        return {"status": "erro", "mensagem": "Aluguel já existente com esse ID."}

    aluguel = simula_aluguel(data_fim, id_carro)
    if aluguel["status"] == "erro":
        return aluguel  # Retorna o mesmo que simula_aluguel em caso de erro

    # Agora caso o cliente nao exista na base de clientes (com a função de acesso VeirificaClienteExistente), tambem da erro
    # !Faz sentido aqui verificar se o cpf é valido? VER SE ESSA VERIFICAÇÃO É FEITA ANTES
    if not usuario_existe(cpf_cliente): #TODO MUDAR 
        return {"status": "erro", "mensagem": "Cliente não encontrado."}
    
    # Se tudo estiver certo, devemos adicionar o id_cliente, status e retirar o carro da garagem:
    alterar_disponibilidade(id_carro)  # Altera a disponibilidade do carro para não disponível
    aluguel = aluguel["aluguel"]  # Extrai o dicionário de aluguel do retorno da simulação
    aluguel["cpf_cliente"] = cpf_cliente
    
    if not id_aluguel:  # Se não foi passado um ID de aluguel, gera um novo
        #TODO TESTAR SE ESSE DO WHILE FUNCIONA!!
        id_aluguel = int(uuid.uuid4())  # Gera um ID único para o aluguel
    while verifica_aluguel_existente(id_aluguel):
        id_aluguel = int(uuid.uuid4())
    
    aluguel["id_aluguel"] = id_aluguel  # Define o ID do aluguel
    aluguel["status"] = 1  # Define o status como ativo
    #TODO Retorno com status sucesso??
    alugueis.append(aluguel)  # Adiciona o aluguel à lista de aluguéis
    
    retorno = {
        "status": "sucesso",
        "aluguel": aluguel
    }
    return retorno

def exibe_aluguel(cpf_cliente: str) -> list[dict] | int: #TODO Fazer funcao de exibe_aluguel
    """
    ESPECIFICAÇÃO DE FUNÇÃO:
    A) NOME: exibe_aluguel()

    B) OBJETIVO:   
    Retornar todos os aluguéis associados a um cliente específico, identificado pelo seu CPF. Se o cliente não existir, retorna -1.

    C) ACOPLAMENTO:
    PARÂMETRO 1:cpf_cliente (string)
    CPF do cliente para o qual se deseja listar os aluguéis.

    RETORNO 1:-1
    Se o cliente com o CPF informado **não existir** na lista de clientes.

    RETORNO 2: Lista de dicionários
    Se o cliente existir, retorna **uma lista contendo todos os aluguéis associados a esse CPF
    , mesmo que esteja vazia (caso o cliente nunca tenha alugado).


    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    cpf_cliente deve ser uma string representando um CPF válido (não necessariamente no formato, mas ao menos um identificador presente na lista de clientes).

    Assertiva(s) de saída:
    O retorno será um número inteiro (-1) caso o cliente não exista, ou uma lista de dicionários (podendo ser uma lista vazia ou com múltiplos aluguéis).

    E) DESCRIÇÃO:
    1. Verificar se o CPF do cliente existe na lista global `clientes`, utilizando a função `usuario_existe()`.
    2. Se o cliente não existir, retornar -1.
    3. Se o cliente existir, percorrer a lista global `alugueis`.
    4. Para cada aluguel encontrado com o CPF igual ao passado como parâmetro, adicionar o aluguel à lista `alugueis_cliente`.
    5. Retornar a lista `alugueis_cliente`, que pode conter vários aluguéis ou estar vazia.

    F) HIPÓTESES:
    1. Existe uma lista global `alugueis`, onde cada aluguel é representado como um dicionário com ao menos o campo `"cpf_cliente"`.
    2. Existe uma função chamada `usuario_existe()` que retorna True se o CPF existir na lista de clientes, e False caso contrário.
    3. A lista de clientes está carregada corretamente no sistema.


    G) RESTRIÇÕES:
    1. O sistema não tem persistência em banco de dados.
    2. Todo o processamento e armazenamento ocorre apenas na memória durante a execução do programa.
    3. O projeto é todo orientado para execução em **linha de comando**, sem interface gráfica.

    """
    #  Primeiro, verifiquemos se o cliente existe:
    if not usuario_existe(cpf_cliente):
        return -1
    
    alugueis_cliente = [] #faz sentido?
    
    for aluguel in alugueis:
        if aluguel["cpf_cliente"] == cpf_cliente:
            alugueis_cliente.append(aluguel)
    
    
    return alugueis_cliente

def verifica_aluguel_existente(id_aluguel: int) -> bool:
    """
    ESPECIFICAÇÃO DE FUNÇÃO:

    A) NOME: verifica_aluguel_existente()

    B) OBJETIVO:
    Verificar se existe um aluguel com o ID especificado dentro da lista global de aluguéis. Retorna `True` se o aluguel existir e `False` caso contrário.


    C) ACOPLAMENTO:
    PARÂMETRO 1: id_aluguel(inteiro)
    Representa o identificador único de um aluguel que se deseja verificar.

    RETORNO 1: True
    Se existir um aluguel com o `id_aluguel` informado na lista de aluguéis.

    RETORNO 2: False
    Se não existir nenhum aluguel com esse ID na lista.


    D) CONDIÇÕES DE ACOPLAMENTO:
    Assertiva(s) de entrada:
    O parâmetro `id_aluguel` é um número inteiro positivo, representando um possível ID de aluguel.

    Assertiva(s) de saída:
    O retorno será sempre um valor booleano (`True` ou `False`).


    E) DESCRIÇÃO:
    1. Percorrer a lista global `alugueis`.
    2. Para cada aluguel na lista, comparar o campo `"id_aluguel"` com o valor passado por parâmetro.
    3. Se encontrar um aluguel cujo ID seja igual ao informado, retornar `True`.
    4. Caso percorra toda a lista sem encontrar, retornar `False`.


    F) HIPÓTESES:
    1. Existe uma lista global chamada `alugueis`, onde cada aluguel é representado como um dicionário contendo, no mínimo, a chave `"id_aluguel"`.
    2. Os IDs de aluguel são únicos dentro da lista.


    G) RESTRIÇÕES:
    1. A função depende da existência e integridade da lista global `alugueis`.
    2. O projeto é orientado a execução via linha de comando, sem uso de banco de dados ou interface gráfica.
    3. Todo o processamento é feito em memória.
    """
    for aluguel in alugueis:
        if aluguel["id_aluguel"] == id_aluguel:
            return True #se acharmos o aluguel passado como parâmetro, retornamos True
    return False #caso contrário, retornamos False

def atualizaAluguel(id_aluguel: int, data_devolucao: str) -> bool:
    """
    Nome: atualizaAluguel
    Objetivo: Atualiza as informações de um aluguel existente.
    Acoplamento:
        Parâmetros: id_aluguel (int) - ID do aluguel a ser atualizado.
        Retorno: bool - True se o aluguel foi atualizado com sucesso, False caso contrário.
    Condições de Acoplamento: Definidas no cabeçalho da função.
    Descrição:
        A função verifica se o aluguel com o ID fornecido existe e, se existir, atualiza suas informações.
        Retorna True se a atualização for bem-sucedida, ou False caso o aluguel não exista.
    Hipóteses: -
    Restrições: -
    
    Pseudoinstruções extensões foram utilizadas para melhor entendimento do código.
    """

    for aluguel in alugueis:
        if aluguel["id_aluguel"] == id_aluguel:
            # Aqui você pode atualizar as informações do aluguel conforme necessário
            # Por exemplo, vamos atualizar a data de devolução e o status
            aluguel["data_devolucao"] = datetime.strptime(data_devolucao, '%d/%m/%Y')  # Define a data de devolução como a data atual
            aluguel["status"] = 0  # Define o status como finalizado (0)
            
            return True

    return False

def atualizaJsonAluguel(caminho: str = 'base/alugueis.json') -> int:
    """
    Nome: atualizaJsonAluguel

    Objetivo:
        Persistir a lista global `alugueis` no arquivo JSON indicado.

    Acoplamento (parâmetros / retorno):
        arquivo_json : str   – caminho (relativo ou absoluto) do arquivo .json.
        Retorno : int
        alugueis            0  → gravação concluída com sucesso
                            -1  → erro de escrita (IOError, PermissionError, etc.)
    """
    caminho = Path(caminho)
    if not caminho.is_file():
        print("Arquivo não encontrado — operação cancelada.")
        return -1

    try:
        with caminho.open("w", encoding="utf-8") as f:
            json.dump(alugueis, f, ensure_ascii=False, indent=4)
        return 0
    except IOError as e:
        print(f"Erro ao escrever no arquivo: {e}")
        return -1                     # falha de I/O


def calculaMulta(id_aluguel):
    """
    ESPECIFICAÇÃO DE FUNÇÃO:

    A) NOME: calculaMulta()

    B) OBJETIVO: calcular a multa de um aluguel terminado passado como parâmetro. Se o aluguel passado como parâmetro não existir, retorna
    -1; se o aluguel não tiver o status = 0 (o que indica que ele acabou), retorna -3; se a data de fim do aluguel é igual a data de devolução
    do carro, retorna 0 (porque não há multa); se nenhum desses casos ocorrer, retorna a multa calculada da seguinte forma: dias_atraso * 50 + 100

    C)ACOPLAMENTO:
    PARÂMETRO 1: ID_ALUGUEL
    A função deve receber um id de aluguel para calcular a multa daquele aluguel, caso haja.


    RETORNO 1: -1
    Se o aluguel passado como parâmetro não existe, retorna -1

    RETORNO 2: -3
    Se o aluguel não tiver o status = 0 (o que indica que ele acabou), retorna -3

    RETORNO 3: 0
    Se a data de fim do aluguel é igual a data de devolução do carro, retorna 0 (porque não há multa)

    RETORNO 4: multa calculada
    Se nenhum dos casos acima ocorrer, retorna a multa calculada da seguinte forma:
    100 + 50*dias_atraso

    D)CONDIÇÕES DE ACOPLAMENTO:

    Assertiva(s) de entrada:
    - ID do aluguel passado como parâmetro é um valor inteiro

    Assertiva(s) de saída:
    - O retorno da função deve ser um número inteiro, indicando se o aluguel não existe (-1), se o aluguel ainda não
    acabou (-3), se não há multa (0), ou a multa propriamente dita.

    E)DESCRIÇÃO 
    Passo 1: fazer um loop para percorrer cada aluguel

    Passo 2: Perguntar, para cada aluguel, se seu ID corresponde ao ID passado como parâmetro

    Passo 3: Se o ID do aluguel for igual ao ID passado como parâmetro, checamos seu status.
    3.1: se o status do aluguel for diferente de 0 (o que indica que ele foi terminado), retorna -3.
    3.2: se o status for 0 e se a data de fim for igual a data de devolução, retorna 0.
    3.3: Se não for nenhum desses casos, calculamos o dia de atraso baseando-se na diferença de dias entre a data de fim e a
    data de devolução, calculamos a multa e retornamos-a.


    F) HIPÓTESES: 
    1 - É preciso que exista uma lista de aluguéis que possa ser usada na função com os campos de id, data_devolucao, data_inicio, status e data_fim, no mínimo.
    2 - Não necessariamente as datas de fim e devolução precisam ser iguais. Se elas forem diferentes, haverá multa.
    
    G) RESTRIÇÕES:
    1 - O desenvolvimento dessa função, assim como de todas as outras, terá como foco o uso em command line, sem interface gráfica.
    2 - Não há persistência em banco de dados: a lista de aluguéis é mantida em memória.
    """
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -1.
    

    #Agora, uma vez que o aluguel existe na base de dados, precisamos checar se o status dele é 0, o que indica que o aluguel foi acabado. Se não for 0:
    #retornar -3
    for aluguel in alugueis:
        if aluguel["id_aluguel"] == id_aluguel:
            
            if aluguel["status"] != 0:
                return -3

            #Vamos verificar se a data de devolução do veículo desse aluguel é 
            #igual a data de fim estabelecida no aluguel. Caso as duas sejam iguais, não existe multa, e então retornamos 0.
            if aluguel["data_fim"] == aluguel["data_devolucao"]:
                return 0
            
            #Se a função não tiver retornado nada até agora, quer dizer que o aluguel existe na Base de Dados e que a data de 
            #devolução não é igual a data de fim estabelecida, havendo uma multa que será calculada da seguinte forma:
            #multa = RS  100 + 50  * dias de atraso
            data_fim_dt = datetime.strptime(aluguel["data_fim"], '%d/%m/%Y')
            data_devolucao_dt = datetime.strptime(aluguel["data_devolucao"], '%d/%m/%Y')
            dias_atraso = (data_devolucao_dt - data_fim_dt).days
            
            multa = 100 + 50*dias_atraso
            
            return multa

    return -1

def devolveVeiculo(id_aluguel: int, cpf_cliente: str, data_devolucao: str):
    """
     ESPECIFICAÇÃO DE FUNÇÃO
    A) NOME: devolveVeiculo()

    B) OBJETIVO: Finalizar um aluguel de veículo, atualizando a data de devolução e o 
    status do aluguel, após validar a existência do aluguel, o CPF do cliente e o status atual.

    C) ACOPLAMENTO:
    PARÂMETROS:
    id_aluguel (inteiro): Identificador único do aluguel.
    cpf_cliente (string): CPF do cliente responsável pelo aluguel.

    RETORNOS:
    -2: Caso o aluguel não exista na base de dados.
    -1: Caso o CPF fornecido não corresponda ao CPF do cliente do aluguel.
    -3: Caso o aluguel já tenha sido finalizado anteriormente.
    0: Se a devolução for registrada com sucesso.

    D) CONDIÇÕES DE ACOPLAMENTO:
    AE:
    O id_aluguel deve ser um inteiro.
    O cpf_cliente deve ser uma string válida.

    AS:
    A função sempre retorna um número inteiro, representando o código de status da operação.


    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de aluguéis (alugueis) procurando o aluguel com o id_aluguel correspondente.

    Passo 2: Se o aluguel não for encontrado, retornar -2.

    Passo 3: Se o CPF informado for diferente do CPF registrado no aluguel, retornar -1.

    Passo 4: Se o aluguel já tiver sido finalizado (status == 0), retornar -3.

    Passo 5: Se todas as validações passarem:
    1) Ler a data de devolução via input.
    2) Atualizar o campo data_devolucao com essa data.
    3) Alterar o status do aluguel para 0 (finalizado).
    4) Chamar a função alterar_disponibilidade para atualizar a disponibilidade do veículo.
    5) Retornar 0.

    F) HIPÓTESES:
    Existe uma lista global chamada alugueis, contendo os dados dos aluguéis.
    Existe uma função chamada alterar_disponibilidade(id_carro) que atualiza a disponibilidade do carro.
    O formato da data digitada será validado posteriormente.


    G) RESTRIÇÕES:
    O desenvolvimento é focado para uso em linha de comando, sem interface gráfica.
    Não há persistência em banco de dados: a lista de aluguéis é mantida em memória.
    """
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -2.
    
    if valida_data(data_devolucao) != 0 :
        return -4
    
    for i in range(len(alugueis)):
        if alugueis[i]["id_aluguel"] == id_aluguel:
            if alugueis[i]["cpf_cliente"] != cpf_cliente: 
                return -1 #Após essa checagem, garantimos que o aluguel existe na base de dados. No entanto, o cpf passado como parâmetro pode ser diferente daquele do aluguel. Se for, retorna-1
            if alugueis[i]["status"] == 0: 
                return -3  #Se o id do aluguel corresponder a um aluguel já finalizado, então o veículo já foi devolvido, retornando -3
            

            if (datetime.strptime(data_devolucao, '%d/%m/%Y') < datetime.strptime(alugueis[i]["data_fim"], '%d/%m/%Y')):
                print("Data de devolução não pode ser anterior à data de fim do aluguel.")
                return -5
            
            alugueis[i]["data_devolucao"] = data_devolucao
            alugueis[i]["status"] = 0
            alterar_disponibilidade(alugueis[i]["id_carro"])  # Aqui você deve chamar a função que altera a disponibilidade do carro na lista de
            #Nesse ponto, garantimos que o aluguel existe, o cpf do cliente bate com o cpf registrado no aluguel, e que o aluguel ainda não foi finalizado. A primeira coisa que faremos é 
            #registrar a data de devolução a partir da leitura da data do usuário, e atualizaro status do aluguel para 0.
            return 0
    return -2 #indica que o aluguel não foi encontrado na base de dados

def geraComprovante(id_aluguel):
    """
 	ESPECIFICAÇÃO DE FUNÇÃO: 
    A) NOME: devolveVeiculo()

    B) OBJETIVO: Finalizar um aluguel de veículo, atualizando a data de devolução e o 
    status do aluguel, após validar a existência do aluguel, o CPF do cliente e o status atual.

    C) ACOPLAMENTO:
    PARÂMETROS:
    id_aluguel (inteiro): Identificador único do aluguel.
    cpf_cliente (string): CPF do cliente responsável pelo aluguel.

    RETORNOS:
    -2: Caso o aluguel não exista na base de dados.
    -1: Caso o CPF fornecido não corresponda ao CPF do cliente do aluguel.
    -3: Caso o aluguel já tenha sido finalizado anteriormente.
    0: Se a devolução for registrada com sucesso.

    D) CONDIÇÕES DE ACOPLAMENTO:
    AE:
    O id_aluguel deve ser um inteiro.
    O cpf_cliente deve ser uma string válida.

    AS:
    A função sempre retorna um número inteiro, representando o código de status da operação.


    E) DESCRIÇÃO:
    Passo 1: Percorrer a lista de aluguéis (alugueis) procurando o aluguel com o id_aluguel correspondente.

    Passo 2: Se o aluguel não for encontrado, retornar -2.

    Passo 3: Se o CPF informado for diferente do CPF registrado no aluguel, retornar -1.

    Passo 4: Se o aluguel já tiver sido finalizado (status == 0), retornar -3.

    Passo 5: Se todas as validações passarem:
    1) Ler a data de devolução via input.
    2) Atualizar o campo data_devolucao com essa data.
    3) Alterar o status do aluguel para 0 (finalizado).
    4) Chamar a função alterar_disponibilidade para atualizar a disponibilidade do veículo.
    5) Retornar 0.

    F) HIPÓTESES:
    Existe uma lista global chamada alugueis, contendo os dados dos aluguéis.
    Existe uma função chamada alterar_disponibilidade(id_carro) que atualiza a disponibilidade do carro.
    O formato da data digitada será validado posteriormente.


    G) RESTRIÇÕES:
    O desenvolvimento é focado para uso em linha de comando, sem interface gráfica.
    Não há persistência em banco de dados: a lista de aluguéis é mantida em memória.
    """
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -1.
    
    for aluguel in alugueis:
        if aluguel["id_aluguel"] == id_aluguel:
           #Uma vez que o aluguel existe, precisamos ver se ele acabou ou não pelo status. Se não acabou, retornar -2
            if aluguel["status"] != 0:
                return -2 
            data_fim_dt = datetime.strptime(aluguel["data_fim"], '%d/%m/%Y')
            data_devolucao_dt = datetime.strptime(aluguel["data_devolucao"], '%d/%m/%Y')            
            diferenca_dias = (data_devolucao_dt - data_fim_dt).days #TODO FAZER FUNCAO AUXILIAR POIS HA REPETISEIBEL DE CODIGO
            
            string = f"""{'-'*20}COMPROVANTE DE TÉRMINO DO ALUGUEL {id_aluguel}{'-'*20}
            CPF DO CLIENTE: {aluguel["cpf_cliente"]}
            DATA DE INÍCIO DO ALUGUEL: {aluguel["data_inicio"]}
            DATA DE FIM DO ALUGUEL: {aluguel["data_fim"]}
            DATA DE DEVOLUÇÃO DO CARRO {aluguel["id_carro"]}: {aluguel["data_devolucao"]}
            VALOR DO ALUGUEL: {aluguel["valor"]}
            DIFERENÇA DE DIAS ENTRE A DATA DE FIM E A DATA DE DEVOLUÇÃO DO CARRO: {diferenca_dias}\n"""
            


            if diferenca_dias <= 0:
                string += "\t    MULTA: INEXISTENTE"
                string += "\t    TOTAL A PAGAR: " + str(aluguel["valor"])
            else:
                possivel_multa = calculaMulta(id_aluguel)
                string += f"\t    MULTA: {possivel_multa}"
                string += "\t    TOTAL A PAGAR: " + str(aluguel["valor"] + possivel_multa)


            return string
    return -1
  # Carrega os aluguéis do arquivo JSON ao iniciar o módulo
# print("Aluguéis disponíveis:", alugueis)  # TODO REMOVER ESSA LINHA DE PRINT


# print(devolveVeiculo(88531139131241034957043246178441734305, "12655270754"))  # Exemplo de uso da função devolveVeiculo
# multeible = calculaMulta(88531139131241034957043246178441734305)
# print(multeible)
# print ("_____________________________________________________________________")
# print(geraComprovante(88531139131241034957043246178441734305))  # Exemplo de uso da função geraComprovante
# Exemplo de uso da função efetua_aluguel


