import os
import time

from cadastra_cliente.cadastra_cliente import (
    cadastrar_cliente,
    exibir_cliente,
    listar_todos_clientes,
    atualizar_cliente,
    excluir_cliente,
    carregar_clientes,
    salvar_clientes,
    validar_cpf
)
from aluguel.aluguel import (
    efetua_aluguel,
    exibe_aluguel,
    simula_aluguel,
    atualizaJsonAluguel,
    recebe_arquivo_alugueis,
    devolveVeiculo,
    geraComprovante,
    calculaMulta
)

from carro.carro import (
    imprimir_carros_disponiveis,
    carregar_carros_de_json,
    atualizar_json_carros
)

COR = {
    "VERMELHO": "\033[91m", "VERDE": "\033[92m", "AMARELO": "\033[93m",
    "AZUL": "\033[94m", "ROXO": "\033[95m", "CIANO": "\033[96m",
    "NEGRITO": "\033[1m", "RESET": "\033[0m"
}

# Funções auxiliares

def limpar_tela():
    print("\n" * 100)

def pausar():
    input(f"\n{COR['AMARELO']}Pressione Enter para continuar...{COR['RESET']}")

# ------ TELA DE CLIENTES ------

def handle_cadastrar_cliente(): #!CHECK
    limpar_tela()
    print(f"{COR['CIANO']}--- Cadastro de Novo Cliente ---{COR['RESET']}")
    dados = {"cpf": input("CPF: "), "nome": input("Nome completo: "), "telefone": input("Telefone: "), "email": input("Email: "), "endereco": input("Endereço: "), "cnh": input("Número da CNH: "), "data_nascimento": input("Data de nascimento (DD/MM/AAAA): ")}
    retorno = cadastrar_cliente(dados)
    if retorno == 0:
        print(f"\n{COR['VERDE']}Cliente cadastrado com sucesso!{COR['RESET']}")
        pausar()
    elif retorno == 1:
        print(f"\n{COR['VERMELHO']}Erro: CPF mal formatado.{COR['RESET']}")
        pausar()
    elif retorno == 2:
        print(f"\n{COR['VERMELHO']}Erro: CPF já cadastrado.{COR['RESET']}")
        pausar()

def handle_exibir_cliente():
    limpar_tela()
    print(f"{COR['CIANO']}--- Exibir Dados de um Cliente ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente que deseja buscar: ")
    cliente = exibir_cliente(cpf)
    if cliente:
        print("\nDados do Cliente:")
        for chave, valor in cliente.items():
            print(f"  {chave.capitalize()}: {valor}")
    else:
        print(f"\n{COR['VERMELHO']}Cliente com CPF {cpf} não encontrado.{COR['RESET']}")
    pausar()

def handle_listar_clientes():
    limpar_tela()
    print(f"{COR['CIANO']}--- Lista de Todos os Clientes ---{COR['RESET']}")
    retorno_listar = listar_todos_clientes()
    if retorno_listar == -1:
        print(f"\n{COR['VERMELHO']} Você pode cadastrar novos clientes!{COR['RESET']}")
    pausar()


def handle_atualizar_cliente():
    limpar_tela()
    print(f"{COR['CIANO']}--- Atualizar Cliente ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente que deseja atualizar: ")
    cliente_atual = exibir_cliente(cpf)
    if not cliente_atual:
        print(f"\n{COR['VERMELHO']}Cliente com CPF {cpf} não encontrado.{COR['RESET']}")
        pausar()
        return
    print("\nDigite os novos dados. Deixe em branco para manter o valor atual.")
    novos_dados = {}
    for chave, valor_antigo in cliente_atual.items():
        novo_valor = input(f"{chave.capitalize()} (atual: {valor_antigo}): ")
        if novo_valor:
            novos_dados[chave] = novo_valor
    if novos_dados:
        if atualizar_cliente(cpf, novos_dados):
            print(f"\n{COR['VERDE']}Cliente atualizado com sucesso!{COR['RESET']}")
        else:
            print(f"\n{COR['VERMELHO']}Erro inesperado ao atualizar.{COR['RESET']}")
    else:
        print("\nNenhum dado foi alterado.")
    pausar()

def handle_excluir_cliente():
    limpar_tela()
    print(f"{COR['CIANO']}--- Excluir Cliente ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente que deseja excluir: ")
    cliente = exibir_cliente(cpf)
    if not cliente:
        print(f"\n{COR['VERMELHO']}Cliente com CPF {cpf} não encontrado.{COR['RESET']}")
        pausar()
        return
    print("\nDados do Cliente a ser excluído:")
    for chave, valor in cliente.items():
        print(f"  {chave.capitalize()}: {valor}")
    confirmacao = input(f"\n{COR['VERMELHO']}{COR['NEGRITO']}Você tem CERTEZA que deseja excluir este cliente? (s/n): {COR['RESET']}").lower()
    if confirmacao == 's':
        if excluir_cliente(cpf):
            print(f"\n{COR['VERDE']}Cliente excluído com sucesso!{COR['RESET']}")
        else:
            print(f"\n{COR['VERMELHO']}Erro ao excluir cliente.{COR['RESET']}")
    else:
        print("\nOperação cancelada.")
    pausar()

def tela_clientes():
    menu_opcoes = {'1': ('Cadastrar Novo Cliente', handle_cadastrar_cliente), '2': ('Listar Todos os Clientes', handle_listar_clientes), '3': ('Exibir Dados de um Cliente', handle_exibir_cliente), '4': ('Atualizar Cliente', handle_atualizar_cliente), '5': ('Excluir Cliente', handle_excluir_cliente)}
    while True:
        limpar_tela()
        print(f"{COR['CIANO']}{COR['NEGRITO']}=== Gerenciamento de Clientes ==={COR['RESET']}\n")
        for key, (text, _) in menu_opcoes.items():
            print(f"{key} - {text}")
        print(f"\n{COR['AMARELO']}0 - Voltar ao Menu Principal{COR['RESET']}")
        print("-" * 35)
        escolha = input("Digite sua opção: ")
        if escolha == '0':
            break
        elif escolha in menu_opcoes:
            menu_opcoes[escolha][1]()
        else:
            print(f"\n{COR['VERMELHO']}Opção inválida! Tente novamente.{COR['RESET']}")
            time.sleep(2)

# ------ TELA DE CARROS ------

def tela_carros():
    limpar_tela()
    imprimir_carros_disponiveis()
    pausar()

# ------ TELA DE ALUGUEL ------



def handle_simula_aluguel():
    limpar_tela()
    print(f"{COR['CIANO']}--- Simular Aluguel de Carro ---{COR['RESET']}")
    id_carro = input("Digite o ID do carro: ")
    
    if not id_carro.isdigit():
        print(f"\n{COR['VERMELHO']}Erro: ID do carro deve ser um número inteiro.{COR['RESET']}")
        pausar()
        return
    
    data_fim = input("Data de fim do aluguel (DD/MM/AAAA): ")
    
    retorno = simula_aluguel(data_fim, int(id_carro))
    
    if retorno.get("status") == "erro":
        print(f"\n{COR['VERMELHO']}Erro: {retorno.get('mensagem')}{COR['RESET']}")
    else:
        print(f"\n{COR['VERDE']}Simulação realizada com sucesso!{COR['RESET']}")
        print(f"Valor total do aluguel: R$ {retorno["aluguel"].get('valor'):.2f}")
    pausar()

def handle_efetua_aluguel():
    limpar_tela()
    print(f"{COR['CIANO']}--- Efetuar Aluguel de Carro ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente: ")

    if validar_cpf(cpf) != 0:
        print(f"\n{COR['VERMELHO']}Erro: CPF inválido.{COR['RESET']}")
        pausar()
        return
    

    id_carro = input("Digite o ID do carro: ")
    if not id_carro.isdigit():
        print(f"\n{COR['VERMELHO']}Erro: ID do carro deve ser um número inteiro.{COR['RESET']}")
        pausar()
        return
    
    data_fim = input("Data de fim do aluguel (DD/MM/AAAA): ")
    retorno = efetua_aluguel( data_fim, int(id_carro), cpf)
    
    if retorno.get("status") == "erro":
        print(f"\n{COR['VERMELHO']}Erro: {retorno.get('mensagem')}{COR['RESET']}")
        pausar()
    else:
        print(f"\n{COR['VERDE']}Aluguel efetuado com sucesso!{COR['RESET']}")
        print(f"Valor total do aluguel: R$ {retorno["aluguel"].get('valor'):.2f}")
        pausar()



def handle_exibe_aluguel():
    limpar_tela()
    print(f"{COR['CIANO']}--- Exibir Aluguel de Carro ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente: ")
    alugueis = exibe_aluguel(cpf) 
    
    if alugueis == -1:
        print(f"\n{COR['VERMELHO']}Usuário não cadastrado!.{COR['RESET']}")
        pausar()
        return
    
    elif alugueis == []:
        print(f"\n{COR['VERMELHO']}Nenhum aluguel encontrado para o CPF {cpf}.{COR['RESET']}")
        pausar()
        return

    else:
        print("\nDados do(s) Aluguel(eis):")
        for i, aluguel_individual in enumerate(alugueis, 1):
            print(f"\n--- Aluguel {i} ---")
            for chave, valor in aluguel_individual.items():
                print(f"  {chave.capitalize()}: {valor}")
        pausar()
        return

def tela_aluguel():
    menu_opcoes = {'1': ('Simular Aluguel', handle_simula_aluguel),'2': ('Efetuar Aluguel', handle_efetua_aluguel), '3': ('Exibir Aluguel', handle_exibe_aluguel)}
    while True:
        limpar_tela()
        print(f"{COR['CIANO']}{COR['NEGRITO']}=== Gerenciamento de Aluguel ==={COR['RESET']}\n")
        for key, (text, _) in menu_opcoes.items():
            print(f"{key} - {text}")
        print(f"\n{COR['AMARELO']}0 - Voltar ao Menu Principal{COR['RESET']}")
        print("-" * 35)
        escolha = input("Digite sua opção: ")
        if escolha == '0':
            break
        elif escolha in menu_opcoes:
            menu_opcoes[escolha][1]()
        else:
            print(f"\n{COR['VERMELHO']}Opção inválida! Tente novamente.{COR['RESET']}")
            time.sleep(2)

# ------ TELA DE DEVOLUÇÃO ------

def handle_devolve_veiculo():
    limpar_tela()
    print(f"{COR['CIANO']}--- Devolver Veículo ---{COR['RESET']}")
    cpf = input("Digite o CPF do cliente: ")
    data_devolucao = input("Data de devolução (DD/MM/AAAA): ")
    id_aluguel = input("Digite o ID do aluguel: ")
    
    if not id_aluguel.isdigit():
        print(f"\n{COR['VERMELHO']}Erro: ID do aluguel deve ser um número inteiro.{COR['RESET']}")
        pausar()
        return

    retorno = devolveVeiculo(int(id_aluguel), cpf, data_devolucao)
    if retorno == 0:
        print(f"\n{COR['VERDE']}Veículo devolvido com sucesso!{COR['RESET']}")
        pausar()
    elif retorno == -1:
        print(f"\n{COR['VERMELHO']}Erro: CPF inválido.{COR['RESET']}")
        pausar()
    elif retorno == -2:
        print(f"\n{COR['VERMELHO']}Erro: Aluguel não encontrado.{COR['RESET']}")
        pausar()
    elif retorno == -3:
        print(f"\n{COR['VERMELHO']}Erro: Veículo já devolvido.{COR['RESET']}")
        pausar()

    elif retorno == -4:
        print(f"\n{COR['VERMELHO']}Erro: Formato inválido da Data de devolução!{COR['RESET']}")
        pausar()
    elif retorno == -5:
        print(f"\n{COR['VERMELHO']}Erro: Data de devolução deve ser maior ou igual à data de fim.{COR['RESET']}")
        pausar()


def handle_gera_comprovante():
    limpar_tela()
    print(f"{COR['CIANO']}--- Gerar Comprovante de Devolução ---{COR['RESET']}")
    id_aluguel = input("Digite o ID do aluguel: ")
    if  not id_aluguel.isdigit():
        print(f"\n{COR['VERMELHO']}Erro: ID do aluguel deve ser um número inteiro.{COR['RESET']}")
        pausar()
        return
    retorno = geraComprovante(int(id_aluguel))
    
    if type(retorno) is str:
        print(f"\n{COR['VERDE']}Comprovante gerado com sucesso!{COR['RESET']}")
        print(retorno)
    elif retorno == -1:
        print(f"\n{COR['VERMELHO']}Erro: Aluguel não encontrado.{COR['RESET']}")
    elif retorno == -2:
        print(f"\n{COR['VERMELHO']}Erro: Aluguel ainda não foi terminado!.{COR['RESET']}")
    else:
        print(f"\n{COR['VERMELHO']}Erro: Falha ao gerar comprovante.{COR['RESET']}")
    
    pausar()

def handle_calcula_multa():
    limpar_tela()
    print(f"{COR['CIANO']}--- Calcular Multa por Atraso ---{COR['RESET']}")
    id_aluguel = input("Digite o ID do aluguel: ")
    if not id_aluguel.isdigit():
        print(f"\n{COR['VERMELHO']}Erro: ID do aluguel deve ser um número inteiro.{COR['RESET']}")
        pausar()
        return
    retorno = calculaMulta(int(id_aluguel))
    if retorno != -3:
        print(f"\n{COR['VERDE']}Multa calculada com sucesso!{COR['RESET']}")
        print(f"Valor da multa: R$ {retorno:.2f}")
        pausar()
    else:
        print(f"\n{COR['VERMELHO']}Erro: Carro não devolvido.{COR['RESET']}")

def tela_devolucao():
    menu_opcoes = {'1': ('Devolver Veículo', handle_devolve_veiculo),'2': ('Gerar Comprovante de Devolução', handle_gera_comprovante), '3': ('Calcular Multa por Atraso', handle_calcula_multa)}
    while True:
        limpar_tela()
        print(f"{COR['CIANO']}{COR['NEGRITO']}=== Gerenciamento de Devolução ==={COR['RESET']}\n")
        for key, (text, _) in menu_opcoes.items():
            print(f"{key} - {text}")
        print(f"\n{COR['AMARELO']}0 - Voltar ao Menu Principal{COR['RESET']}")
        print("-" * 35)
        escolha = input("Digite sua opção: ")
        if escolha == '0':
            break
        elif escolha in menu_opcoes:
            menu_opcoes[escolha][1]()
        else:
            print(f"\n{COR['VERMELHO']}Opção inválida! Tente novamente.{COR['RESET']}")
            time.sleep(2)

# ------ MENU PRINCIPAL ------

def mostrar_menu_principal():
    limpar_tela()
    print(f"{COR['AZUL']}{COR['NEGRITO']}--- Sistema de Aluguel de Carros (Terminal) ---{COR['RESET']}")
    print("1. Clientes\n2. Carros\n3. Aluguel\n4. Devolução")
    print(f"{COR['VERMELHO']}5. Sair{COR['RESET']}\n" + "-" * 45)

def main():
    resultado_alugueis = recebe_arquivo_alugueis()
    if resultado_alugueis == -1:
        print(f"\n{COR['VERMELHO']}Erro ao decodificar arquivo de alugueis. Tente novamente mais tarde!{COR['RESET']}")
        time.sleep(2)
        exit(-1)
    
    if resultado_alugueis == -2: 
        print(f"\n{COR['VERMELHO']}Erro de IO no arquivo alugueis! Tente novamente mais tarde.{COR['RESET']}")
        time.sleep(2)
        exit(-2) 
    

    resultado_clientes = carregar_clientes()
    if resultado_clientes == -1:
        print(f"\n{COR['VERMELHO']}Erro ao decodificar arquivo de clientes, tente novamente mais tarde!{COR['RESET']}")
        time.sleep(2)
        exit(-3)

    if resultado_clientes == -2:
        print(f"\n{COR['VERMELHO']}Erro de IO no arquivo clientes! Tente novamente mais tarde.{COR['RESET']}")
        time.sleep(2)
        exit(-4)

        
    resultado_carros = carregar_carros_de_json()

    if resultado_carros == -1:
        print(f"\n{COR['VERMELHO']}Erro ao decodificar arquivo de carros, tente novamente mais tarde!{COR['RESET']}")
        time.sleep(2)
        exit(-5)
    if resultado_carros == -2:
        print(f"\n{COR['VERMELHO']}Erro de IO no arquivo carros! Tente novamente mais tarde.{COR['RESET']}")
        time.sleep(2)
        exit(-6)

    
    """Função principal que contém o loop do programa."""
    while True:
        mostrar_menu_principal()
        escolha = input("Digite o número da opção desejada: ")
        if escolha == '1':
            tela_clientes()
        elif escolha == '2':
            tela_carros()
        elif escolha == '3':
            tela_aluguel()
        elif escolha == '4':
            tela_devolucao()
        elif escolha == '5':
            break
        else:
            print(f"\n{COR['VERMELHO']}Opção inválida! Tente novamente.{COR['RESET']}")
            time.sleep(2)

    atualizaJsonAluguel()
    atualizar_json_carros()
    salvar_clientes()
    limpar_tela()
    print(f"{COR['AZUL']}{COR['NEGRITO']}Obrigado por usar o FLAVO LOCADORA! Até logo.{COR['RESET']}")
    
# Ponto de entrada do script
if __name__ == "__main__":
    main()