import time
import os
from tqdm import tqdm
from unidecode import unidecode



class carrinho:
    def __init__(self):
        self.lista_compras= []
    def ler_alimentos(self, msg= "Adicione um alimento ao carrinho: "):
        a = unidecode.input(str, msg)
        self.lista_compras.append(a)
        if not self.lista_compras:
            print("Não há nenhum item no carrinho")
    def listagem(self):
        print("Items no carrinho: ", ", ".join(map(str, self.lista_compras)))
    def desligar(self):
        os.system('cls')
        print("Encerrando o sistema...")
        # unit='s' mostra que o progresso é em segundos
        for i in tqdm(range(5), desc="Desligando", unit="s", bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}s'):
            time.sleep(1)
        print("\nSistema desligado com sucesso!")



    def introduzir(self):

        os.system('cls')
        
        print(30*"-", "BEM VINDO AO MERCADINHO",30*"-")

        time.sleep(2)
        while True:
            op =input("1. Adicionar itens no carrinho: " \
            "2. Mostrar itens do carrinho: ").lower().strip()

            match op:
                case ("1", "adicionaritensnocarrinho", "adicionar"):
                    self.ler_alimentos()
                    self.listagem()
                    while True:
                        opcao = unidecode.input("Deseja adicionar outro item no carrinho ? (S/N)")
                        if opcao in ("s", "sim"):
                            self.ler_alimentos()
                            self.listagem()
                        elif opcao in ("n", "nao"):
                            os.system('cls')
                            self.listagem()
                            time.sleep(2)
                            self.desligar()
                            break

exe = carrinho()
exe.introduzir()
