import os
os.system('cls')
def carregar_banco_de_dados():
    try:
        # Abre o arquivo e lê todas as linhas, removendo espaços e quebras de linha
        with open("alimentos.txt", "r", encoding="utf-8") as arquivo:
            # Criamos um "set" para buscas instantâneas
            return {linha.strip().lower() for linha in arquivo if linha.strip()}
    except FileNotFoundError:
        print("Erro: O arquivo 'alimentos.txt' não foi encontrado!")
        return set()

def validar_alimento():
    # 1. Carrega os dados do arquivo para a memória
    banco_alimentos = carregar_banco_de_dados()
    
    if not banco_alimentos:
        return

    # 2. Entrada do usuário
    entrada = input("Digite o nome de um alimento: ").strip().lower()

    # 3. Verificação
    if entrada in banco_alimentos:
        print(f"Sucesso! '{entrada}' está no banco de dados. Continuando código...")
        # Seu código continua aqui
    else:
        print("Alerta: Digite um nome de alimento!!")

# Executa o teste
validar_alimento()
