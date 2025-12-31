class Livro:
    def __init__(self, titulo, autor, ano, genero, ISBN, qntd_estoque):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.genero = genero
        self.ISBN = ISBN
        self.qntd_estoque = qntd_estoque

class Users:
    def __init__(self, ID, nome):
        self.ID = ID
        self.nome = nome
        self.livros_emprestados = []


class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []

    def adicionar_livros(self, titulo, autor, ano, genero, ISBN, quantidade):
        for item in self.livros:
            if item.ISBN == ISBN:
                item.qntd_estoque = item.qntd_estoque + quantidade
                return
        novo = Livro(titulo, autor, ano, genero, ISBN, quantidade)
        self.livros.append(novo)

    def cadastrar_usuario(self, ID, nome):
        for user in self.usuarios:
            if user.ID == ID:
                return False
        novo = Users(ID, nome)
        self.usuarios.append(novo)

    def buscar_livro_por_ISBN(self, ISBN):
        for livro in self.livros:
            if livro.ISBN == ISBN:
                return livro
        return None
    
    def buscar_usuario_por_ID(self, ID):
        for user in self.usuarios:
            if user.ID == ID:
                return user
        return None
    

    def emprestar_livro(self, ID, ISBN):
        user = self.buscar_usuario_por_ID(ID)
        livro = self.buscar_livro_por_ISBN(ISBN)

        if user is None:
            return 1

        if livro is None:
            return 2
        
        if livro in user.livros_emprestados:
            return 3

        if livro.qntd_estoque > 0:
            user.livros_emprestados.append(livro)
            livro.qntd_estoque -= 1
            return 4
        else:   
            return 0

    def devolver_livro(self, ID, ISBN):
        user = self.buscar_usuario_por_ID(ID)
        livro = self.buscar_livro_por_ISBN(ISBN)
        if user is None:
            return 1

        if livro is None:
            return 2
        
        if livro in user.livros_emprestados:
            user.livros_emprestados.remove(livro)
            livro.qntd_estoque += 1
            return 3
        return 0

    def listar_livros(self):
        return self.livros


    def listar_usuarios(self):
        return self.usuarios    
