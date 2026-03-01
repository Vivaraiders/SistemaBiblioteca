from Classes.biblioteca import Biblioteca
from Classes.setor import Setor
from Classes.livro import Livro

while True:
    print("\n" + "-"*50)
    print("MENU")
    
    print("\nBIBLIOTECA")
    print("1 - Criar biblioteca")
    print("2 - Listar bibliotecas")
    print("3 - Procurar biblioteca")
    print("4 - Alterar nome da biblioteca")
    print("5 - Alterar status da biblioteca")
    print("6 - Deletar biblioteca")
    
    print("\nSETOR")
    print("7 - Criar setor")
    print("8 - Listar setores de uma biblioteca")
    print("9 - Deletar setor")
    
    print("\nGÊNERO")
    print("10 - Criar gênero manualmente em setor")
    
    print("\nLIVRO")
    print("11 - Adicionar livro a um gênero")
    print("12 - Remover livro")
    print("13 - Listar livros de um setor")
    
    print("\n14 - Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        nome = input("Nome da nova biblioteca: ")
        biblioteca = Biblioteca(nome)
        print(f"Biblioteca '{nome}' criada!")

    elif escolha == "2":
        Biblioteca.listar_bibliotecas()

    elif escolha == "3":
        nome = input("Nome da biblioteca: ")
        Biblioteca.procurar_biblioteca(nome)

    elif escolha == "4":
        nome = input("Biblioteca que deseja renomear: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome), None)
        if biblioteca:
            novo_nome = input("Novo nome: ")
            biblioteca.mudar_nome(novo_nome)
            print("Nome alterado com sucesso!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "5":
        nome = input("Biblioteca que deseja alterar status: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome), None)
        if biblioteca:
            biblioteca.alterar_status()
            print(f"Status alterado para {biblioteca.ativo}")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "6":
        nome = input("Biblioteca que deseja deletar: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome), None)
        if biblioteca:
            biblioteca.deletar_biblioteca()
            print("Biblioteca deletada!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "7":
        nome_bib = input("Biblioteca onde criar o setor: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Nome do setor: ")
            setor = Setor(nome_setor)
            biblioteca.adicionar_setor(setor)
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "8":
        nome_bib = input("Biblioteca que deseja listar setores: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            biblioteca.listar_setores()
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "9":
        nome_bib = input("Biblioteca onde deletar setor: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Nome do setor a deletar: ")
            if nome_setor in biblioteca.setores:
                del biblioteca.setores[nome_setor]
                print(f"Setor '{nome_setor}' deletado!")
            else:
                print("Setor não encontrado!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "10":
        nome_bib = input("Biblioteca: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Setor para criar gênero: ")
            setor = biblioteca.setores.get(nome_setor)
            if setor:
                nome_genero = input("Nome do gênero: ")
                if nome_genero in setor.livros:
                    print("Gênero já existe!")
                else:
                    setor.livros[nome_genero] = []
                    print(f"Gênero '{nome_genero}' criado no setor '{nome_setor}'")
            else:
                print("Setor não encontrado!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "11":
        nome_bib = input("Biblioteca: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Setor: ")
            setor = biblioteca.setores.get(nome_setor)
            if setor:
                nome_livro = input("Nome do livro: ")
                ano = int(input("Ano de lançamento: "))
                autor = input("Autor: ")
                genero = input("Gênero: ")
                livro = Livro(nome_livro, ano, autor, genero)
                setor.adicionar_livro(livro)
            else:
                print("Setor não encontrado!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "12":
        nome_bib = input("Biblioteca: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Setor: ")
            setor = biblioteca.setores.get(nome_setor)
            if setor:
                nome_genero = input("Gênero do livro: ")
                lista = setor.livros.get(nome_genero)
                if lista:
                    nome_livro = input("Nome do livro a remover: ")
                    livro = next((l for l in lista if l.nome == nome_livro), None)
                    if livro:
                        setor.remover_livro(livro)
                    else:
                        print("Livro não encontrado!")
                else:
                    print("Gênero não encontrado!")
            else:
                print("Setor não encontrado!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "13":
        nome_bib = input("Biblioteca: ")
        biblioteca = next((b for b in Biblioteca.bibliotecas if b.nome == nome_bib), None)
        if biblioteca:
            nome_setor = input("Setor: ")
            setor = biblioteca.setores.get(nome_setor)
            if setor:
                setor.listar_livros()
            else:
                print("Setor não encontrado!")
        else:
            print("Biblioteca não encontrada!")

    elif escolha == "14":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")