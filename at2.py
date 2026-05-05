# 2. crie um programa que o usuario possa digitar a quantidade desejada de notas de um determinado aluno
# (nota minima 0 e nota maxima 10) e o 
# programa calcula a media desse aluno e, ao final, imprima se o aluno está (aprovado >=7, 
#reprovado recuperação)

import time
import os
from unidecode import unidecode
from tqdm import tqdm



class notas:
    def __init__(self):
        self.lista_nums= []
    def ler_nums(self, msg= "Adicione uma nota : "):
        while True:
            a = float(input(msg))
            if a >10 or a<0:
                print("Erro!! Digite uma nota de 0-10")
            else:
                self.lista_nums.append(a)
                return
    def listagem(self):
        self.lista_nums.sort()
        print("Notas digitadas: ", ", ".join(map(str, self.lista_nums)))
        if not self.lista_nums:
            print("Não há nenhuma nota ainda")
    
    def desligar(self):
        os.system('cls')
        print("Encerrando o sistema...")
        # unit='s' mostra que o progresso é em segundos
        for i in tqdm(range(5), desc="Desligando", unit="s", bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}s'):
            time.sleep(1)
        print("\nSistema desligado com sucesso!")
    def calculo(self):
        media= sum(self.lista_nums) / len(self.lista_nums)
        return media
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
                print(f'Sua média é {self.calculo()}')
                time.sleep(2)
                self.desligar()
                break

exe = notas()
exe.introduzir()
