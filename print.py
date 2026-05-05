lista = ['Ana', 'Bruno', 'Carla', 'Daniel', 'Eduarda', 
    'Felipe', 'Gabriela', 'Henrique', 'Isabela', 'João', 
    'Kátia', 'Leonardo', 'Marina', 'Natan', 'Olívia'
]

# g = 'Gabriel Fialho'
# lista[0] = g

lista.insert(1, 'Gabriel fialho')



for i in range(len(lista)):
    print(f'No {i+1} lugar, está o nome {lista[i]} ')