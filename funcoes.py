lista_tarefas = []
prioridades = ["Baixa", "Média", "Alta"]
categorias = ["Lazer", "Saúde", "Trabalho", "Estudos", "Doméstica"]


def adicionarTarefa():
    nova_tarefa = input(
        """
QUAL TAREFA VOCÊ QUER ADICIONAR?
"""
    )
    while True:
        prioridade = ""
        print(
            """
QUAL PRIORIDADE DA TAREFA?"""
        )
        for index, element in enumerate(prioridades):
            print(f"{index +1} - {element}")
        try:
            prioridade_escolhida = int(input("Digite o número da prioridade: "))
            if prioridade_escolhida >= 1 and prioridade_escolhida <= 5:
                prioridade = prioridades[prioridade_escolhida - 1]
                break
        except ValueError:
            print("DIGITE UMA OPÇÃO VÁLIDA.")
    while True:
        categoria = ""
        print(
            """
QUAL CATEGORIA DA TAREFA?"""
        )
        for index, element in enumerate(categorias):
            print(f"{index + 1} - {element}")
        try:
            categoria_escolhida = int(input("Digite o número da categoria: "))
            if categoria_escolhida >= 1 and categoria_escolhida <= 5:
                categoria = categorias[categoria_escolhida - 1]
                break
        except ValueError:
            print("DIGITE UMA OPÇÃO VÁLIDA.")
    status = "[ ]Pendente"

    dict_tarefa = {
        "Tarefa": nova_tarefa,
        "Prioridade": prioridade,
        "Categoria": categoria,
        "Status": status,
    }
    lista_tarefas.append(dict_tarefa)
    return f"A tarefa {nova_tarefa} foi adicionada com sucesso!"


def exibirLista():
    if len(lista_tarefas) == 0:
        print("A LISTA DE TAREFAS ESTÁ VAZIA")
    else:
        print("LISTA DE TAREFAS ATUAL")
        for index, element in enumerate(lista_tarefas):
            print(f"{index +1} - {element['Tarefa']} - {element['Status']}")


def filtrarPrioridade():
    print("-=-=-=-=-=-=-=- PRIORIDADES -=-=-=-=-=-=-=-")
    for index, element in enumerate(prioridades):
        print(f"{index + 1} - {element}")
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=--=-=-=-=-=-=-=-=-")
    try:
        prioridade_escolhida = int(input("digite o indice da prioridade: "))
        for element in lista_tarefas:
            if element["Prioridade"] == prioridades[prioridade_escolhida - 1]:
                print(f"{element['Tarefa']} - {element['Status']}")
                break
    except ValueError:
        print("OPÇÃO INVÁLIDA, OPERAÇÃO CANCELADA.")


def filtrarCategoria():
    print("-=-=-=-=-=-=-=- CATEGORIAS -=-=-=-=-=-=-=-")
    for index, element in enumerate(categorias):
        print(f"{index + 1} - {element}")
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=--=-=-=-=-=-=-=-=-")
    try:
        categoria_escolhida = int(input("digite o indice da categoria: "))
        for element in lista_tarefas:
            if element["Categoria"] == categorias[categoria_escolhida - 1]:
                print(f"{element['Tarefa']} - {element['Status']}")
    except ValueError:
        print("OPÇÃO INVÁLIDA, OPERAÇÃO CANCELADA.")


def concluirTarefa():
    if len(lista_tarefas) == 0:
        print("A LISTA DE TAREFAS ESTÁ VAZIA")
    else:
        exibirLista()
        print("QUAL TAREFA VOCÊ CONCLUIU?")
        try:
            opcao_escolhida = int(input("Digite o número da tarefa: "))
            lista_tarefas[opcao_escolhida - 1]["Status"] = "[X] Concluída"
        except ValueError:
            print("DIGITE UMA OPÇÃO VÁLIDA.")
    return f"A tarefa {lista_tarefas[opcao_escolhida-1]['Tarefa']} foi marcada como concluída"
