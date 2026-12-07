import json
import os

ARQUIVO = "alunos.json"


def carregar_dados():
    """Carrega os alunos salvos no arquivo JSON."""
    if not os.path.exists(ARQUIVO):
        return []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (json.JSONDecodeError, OSError):
        print("Não foi possível ler o arquivo de dados. Uma lista vazia será utilizada.")
        return []


def salvar_dados(alunos):
    """Salva a lista de alunos no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(alunos, arquivo, ensure_ascii=False, indent=4)


def proximo_id(alunos):
    if not alunos:
        return 1
    return max(aluno["id"] for aluno in alunos) + 1


def incluir_aluno(alunos):
    print("\n--- INCLUIR ALUNO ---")
    nome = input("Nome: ").strip()
    curso = input("Curso: ").strip()
    cidade = input("Cidade: ").strip()

    if not nome or not curso or not cidade:
        print("Todos os campos devem ser preenchidos.")
        return

    aluno = {
        "id": proximo_id(alunos),
        "nome": nome,
        "curso": curso,
        "cidade": cidade
    }
    alunos.append(aluno)
    salvar_dados(alunos)
    print("Aluno cadastrado com sucesso!")


def listar_alunos(alunos):
    if not alunos:
        print("\nNenhum aluno cadastrado.")
        return

    print("\nID | Nome | Curso | Cidade")
    print("-" * 55)
    for aluno in alunos:
        print(f'{aluno["id"]} | {aluno["nome"]} | {aluno["curso"]} | {aluno["cidade"]}')


def alterar_aluno(alunos):
    print("\n--- ALTERAR ALUNO ---")
    try:
        codigo = int(input("Digite o ID do aluno: "))
    except ValueError:
        print("Digite um ID válido.")
        return

    for aluno in alunos:
        if aluno["id"] == codigo:
            print("Deixe o campo vazio para manter o valor atual.")
            nome = input(f'Nome ({aluno["nome"]}): ').strip()
            curso = input(f'Curso ({aluno["curso"]}): ').strip()
            cidade = input(f'Cidade ({aluno["cidade"]}): ').strip()

            if nome:
                aluno["nome"] = nome
            if curso:
                aluno["curso"] = curso
            if cidade:
                aluno["cidade"] = cidade

            salvar_dados(alunos)
            print("Cadastro atualizado com sucesso!")
            return

    print("Aluno não encontrado.")


def excluir_aluno(alunos):
    print("\n--- EXCLUIR ALUNO ---")
    try:
        codigo = int(input("Digite o ID do aluno: "))
    except ValueError:
        print("Digite um ID válido.")
        return

    for aluno in alunos:
        if aluno["id"] == codigo:
            confirmacao = input(f'Deseja excluir {aluno["nome"]}? (s/n): ').strip().lower()
            if confirmacao == "s":
                alunos.remove(aluno)
                salvar_dados(alunos)
                print("Aluno excluído.")
            else:
                print("Exclusão cancelada.")
            return

    print("Aluno não encontrado.")


def pesquisar_aluno(alunos):
    print("\n--- PESQUISAR ALUNO ---")
    termo = input("Digite um nome, curso ou cidade: ").strip().lower()

    if not termo:
        print("Digite algum texto para pesquisar.")
        return

    encontrados = []
    for aluno in alunos:
        if (termo in aluno["nome"].lower()
                or termo in aluno["curso"].lower()
                or termo in aluno["cidade"].lower()):
            encontrados.append(aluno)

    if encontrados:
        listar_alunos(encontrados)
    else:
        print("Nenhum resultado encontrado.")


def listar_ordenado(alunos):
    if not alunos:
        print("\nNenhum aluno cadastrado.")
        return

    print("\nOrdenar lista por:")
    print("1 - Nome")
    print("2 - Curso")
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        ordenados = sorted(alunos, key=lambda aluno: aluno["nome"].lower())
    elif opcao == "2":
        ordenados = sorted(alunos, key=lambda aluno: aluno["curso"].lower())
    else:
        print("Opção inválida.")
        return

    listar_alunos(ordenados)


def menu():
    alunos = carregar_dados()

    while True:
        print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
        print("1 - Incluir aluno")
        print("2 - Alterar aluno")
        print("3 - Excluir aluno")
        print("4 - Pesquisar por texto")
        print("5 - Listar alunos em ordem")
        print("6 - Mostrar todos")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            incluir_aluno(alunos)
        elif opcao == "2":
            alterar_aluno(alunos)
        elif opcao == "3":
            excluir_aluno(alunos)
        elif opcao == "4":
            pesquisar_aluno(alunos)
        elif opcao == "5":
            listar_ordenado(alunos)
        elif opcao == "6":
            listar_alunos(alunos)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
