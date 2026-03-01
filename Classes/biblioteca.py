from Classes.setor import Setor


class Biblioteca:
    bibliotecas = []
    def __init__(self, nome):
        self.nome = nome
        self._ativo = False
        self.setores = {}
        Biblioteca.bibliotecas.append(self)

    def __str__(self):
        return self.nome

    def alterar_status(self):
        self._ativo = not self._ativo

    @property
    def ativo(self):
        return "ativada" if self._ativo else "desativada"      

    @classmethod
    def listar_bibliotecas(cls):
        print("-" * 50)
        print(f"{'Nome da biblioteca':<25} | Status")
        for biblioteca in cls.bibliotecas:
            print(f"{biblioteca.nome:<25} | {biblioteca.ativo}")
        print("-" * 50)
        print(f"{'Quantidade de bibliotecas':<25} | {len(cls.bibliotecas)} ")
        print("-" * 50)

    @classmethod
    def procurar_biblioteca(cls, nome):
        encontrou = False
        for biblioteca in cls.bibliotecas:
                if nome.upper() in biblioteca.nome.upper():
                    print(f"achado: {biblioteca.nome}")
                    encontrou = True
        
        if not encontrou:
            print("biblioteca não encontrada!")

    def adicionar_setor(self, setor):
        if setor.nome not in self.setores:
            self.setores[setor.nome] = setor
            print(f"Setor '{setor.nome}' adicionado!")
            return
        print("setor ja existe!!")
         


    def deletar_biblioteca(self):
            Biblioteca.bibliotecas.remove(self)


    def mudar_nome(self, novo_nome):
         if not novo_nome:
              print("Insira o novo nome!")
              return
         self.nome = novo_nome


    def listar_setores(self):
        if not self.setores:
            print("Nenhum setor cadastrado!")
            return
    
        for nome_setor, setor in self.setores.items():
            total_livros = sum(len(lista) for lista in setor.livros.values())
            print(f"Setor: {nome_setor} | Total de livros: {total_livros}")