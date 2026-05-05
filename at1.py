import time
import os
from unidecode import unidecode



class carrinho:
    def __init__(self):
        self.lista_nums= []
    def ler_nums(self, msg= "Adicione um número : "):
        a = int(input(msg))
        self.lista_nums.append(a)

    def listagem(self):
        self.lista_nums.sort()
        print("Números digitados: ", " ,".join(map(str, self.lista_nums)))
        if not self.lista_nums:
            print("Não há nenhum item no carrinho")
    
    def desligar(self):
        os.system('cls')
        for i in range(5, 0, -1):
            if i == 1:
                print("Desligando em 1 segundo...")
            else:
                print(f'Desligando em {i} segundos...')
            time.sleep(1)

    def introduzir(self):

        os.system('cls')
        
        print(30*"-", "BEM VINDO AO Numbs",30*"-")

        time.sleep(2)
        
        self.ler_nums()
        self.listagem()
        while True:
            entrada = input("Deseja adicionar outro número ? (S/N): ")
            opcao = unidecode(entrada).lower().strip()

            if opcao in ("s", "sim"):
                self.ler_nums()
                self.listagem()
            elif opcao in ("n", "nao"):
                os.system('cls')
                self.listagem()
                time.sleep(2)
                self.desligar()
                break

exe = carrinho()
exe.introduzir()
