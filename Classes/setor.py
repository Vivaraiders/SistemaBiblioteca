from Classes.livro import Livro

class Setor:
    
    def __init__(self, nome):
        self.nome = nome
        self.livros = {}  # chave = gênero, valor = lista de livros

    # Adiciona um livro a um gênero existente
    def adicionar_livro(self, obj_livro):
        genero = obj_livro.genero.title()
        if genero not in self.livros:
            print(f"Erro: Gênero '{genero}' não existe no setor '{self.nome}'. Adicione-o primeiro!")
            return
        self.livros[genero].append(obj_livro)
        print(f"Livro '{obj_livro.nome}' adicionado ao gênero '{genero}' no setor '{self.nome}'")

    # Remove um livro pelo objeto
    def remover_livro(self, livro):
        for genero, lista_livros in self.livros.items():
            if livro in lista_livros:
                lista_livros.remove(livro)
                print(f"Livro '{livro.nome}' removido do gênero '{genero}'")
                return
        print(f"Livro '{livro.nome}' não encontrado no setor '{self.nome}'")    

    # Lista todos os livros por gênero
    def listar_livros(self):
        if not self.livros:
            print(f"Setor '{self.nome}' não possui gêneros cadastrados!")
            return

        for genero, lista_livros in self.livros.items():
            print("-" * 50)
            print(f"Gênero: {genero}\n")
            if not lista_livros:
                print("Nenhum livro neste gênero.\n")
                continue
            for livro in lista_livros:
                print(f"Nome do Livro: {livro.nome} \nAno de Lançamento: {livro.lancamento} \nAutor: {livro.autor}\n")