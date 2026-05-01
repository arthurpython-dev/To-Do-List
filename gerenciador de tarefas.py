tarefas = []
while True:
    print('/n1 - adicionar tarefa ')
    print('2 - lista de tarefa ')
    print('3 - sair ')

    opcao= input('escolha: ')
    tarefa = input('tarefa: ')
    if opcao == '1':
        tarefas.append(tarefa)

    elif opcao == '2':
        for i, t in enumerate(tarefas):
            print(f'{i+1} - {t}')

    elif opcao == '3':
        break
