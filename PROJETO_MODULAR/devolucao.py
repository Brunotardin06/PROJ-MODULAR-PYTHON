from datetime import datetime
from aluguel import (verificaAluguelExistente, AtualizaAluguel)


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

    """
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -1.
    
    if verificaAluguelExistente(id_aluguel) == False:
        return -1
    #Agora, uma vez que o aluguel existe na base de dados, precisamos checar se o status dele é 0, o que indica que o aluguel foi acabado. Se não for 0:
    #retornar -3
    if aluguel["status"] != 0:
        return -3

    #Vamos verificar se a data de devolução do veículo desse aluguel é 
    #igual a data de fim estabelecida no aluguel. Caso as duas sejam iguais, não existe multa, e então retornamos 0.
    if aluguel["data_fim"] == aluguel["data_devolução"]:
        return 0
    

    #Se a função não tiver retornado nada até agora, quer dizer que o aluguel existe na Base de Dados e que a data de 
    #devolução não é igual a data de fim estabelecida, havendo uma multa que será calculada da seguinte forma:
    #multa = RS  100 + 50  * dias de atraso
    dias_atraso = (aluguel["data_devolução"] - aluguel["data_fim"]).days
    multa = 100 + 50*dias_atraso
    return multa




def devolveVeiculo(id_aluguel, cpf_cliente, lista_alugueis):
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -2.
    achou = False
    for k in range(len(lista_alugueis)):
        if lista_alugueis[k]["id_aluguel"] == id_aluguel:
            aluguel = lista_alugueis[k]
            achou = True
            break

    if achou == False: return -2 #indica que o aluguel não foi encontrado na base de dados


    #Após essa checagem, garantimos que o aluguel existe na base de dados. No entanto, o cpf passado como parâmetro pode ser diferente daquele do aluguel. Se for, retorna-1
    if aluguel["cpf_cliente"] != cpf_cliente:
        return -1
    
    #Se o id do aluguel corresponder a um aluguel já finalizado, então o veículo já foi devolvido, retornando -3
    if aluguel["status"] == 0:
        return -3
    
    #Nesse ponto, garantimos que o aluguel existe, o cpf do cliente bate com o cpf registrado no aluguel, e que o aluguel ainda não foi finalizado. A primeira coisa que faremos é 
    #registrar a data de devolução a partir da leitura da data do usuário, e atualizaro status do aluguel para 0.
    data_devolucao = input("Digite a data de devolução no formato DD/MM/YYYY: ")
    aluguel["data_devolução"] = datetime.strptime(data_devolucao, "%d/%m/%Y")
    aluguel["status"] = 0

    return 0 #indicando a conclusão da devolução




def geraComprovante(id_aluguel, lista_alugueis):
    #Primeiro, vamos checar se o aluguel existe na lista. Se não existir, retornamos -1.
    achou = False
    for k in range(len(lista_alugueis)):
        if lista_alugueis[k]["id_aluguel"] == id_aluguel:
            aluguel = lista_alugueis[k]
            achou = True
            break

    if achou == False: return -1 #indica que o aluguel não foi encontrado na base de dados


    #Uma vez que o aluguel existe, precisamos ver se ele acabou ou não pelo status. Se não acabou, retornar -2
    if aluguel["status"] != 0:
        return -2
    
    #Uma vez que o aluguel existe e ainda não tenha acabado, geramos um comprovante contendo as seguintes informações:
    #cpf do cliente
    #data de ínicio
    #data de fim
    #data de devolução
    #diferença de dias entre data de fim e data de devolução
    #valor da multa caso haja
    diferenca_dias = (aluguel["data_devolução"] - aluguel["data_fim"]).days
    string = f"""{'-'*20}COMPROVANTE DE TÉRMINO DO ALUGUEL {id_aluguel}{'-'*20}
    CPF DO CLIENTE: {aluguel["cpf_cliente"]}
    DATA DE INÍCIO DO ALUGUEL: {aluguel["data_início"]}
    DATA DE FIM DO ALUGUEL: {aluguel["data_fim"]}
    DATA DE DEVOLUÇÃO DO CARRO {aluguel["id_carro"]}: {aluguel["data_devolução"]}
    DIFERENÇA DE DIAS ENTRE A DATA DE FIM E A DATA DE DEVOLUÇÃO DO CARRO: {diferenca_dias}"""
    

    possivel_multa = calculaMulta(id_aluguel, lista_alugueis)

    if possivel_multa in [-1, 0]:
        string += "MULTA: INEXISTENTE"
    else:
        string += f"MULTA: {possivel_multa}"

    return string
