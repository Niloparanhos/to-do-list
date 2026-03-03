from funcoes import filtrarCategoria
from funcoes import filtrarPrioridade
from funcoes import adicionarTarefa
from funcoes import concluirTarefa
from funcoes import exibirLista

while True:
    menu = input(
        """
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

            ESCOLHA UMA OPÇÃO: 

    1- ADICIONAR TAREFA
    2- LISTAR TAREFAS
    3- MARCAR TAREFA COMO CONCLUIDO
    4- EXIBIR TAREFAS POR PROPRIEDADE
    5- EXIBIR TAREFAS POR CATEGORIA
    0- SAIR

=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

"""
    )

    match menu:
        case "1":
            print(adicionarTarefa())
        case "2":
            exibirLista()
        case "3":
            print(concluirTarefa())
        case "4":
            filtrarPrioridade()
        case "5":
            filtrarCategoria()
        case "0":
            break
        case _:
            print("DIGITE UMA OPÇÃO INVÁLIDA")
