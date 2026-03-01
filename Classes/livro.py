class Livro:
    def __init__(self, nome, lancamento, autor, genero):
        self.nome = nome
        self.lancamento = lancamento
        self.autor = autor
        self.genero = genero

    def alterar_atributo(self, nome_atributo, novo_valor):
        if novo_valor:  
            setattr(self, nome_atributo, novo_valor)
            print(f"{nome_atributo} alterado para: {novo_valor}")
        else:
            print(f"{nome_atributo} inválido!")