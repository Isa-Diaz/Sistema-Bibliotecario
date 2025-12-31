from classes import Biblioteca
import random
import os

biblioteca = Biblioteca()

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


if __name__ == "__main__":

    while True:
        limpar_tela()
        print("\n\033[35m----------- Bem-vindo à Biblioteca Virtual ----------\033[0m")

        print("\n\033[35m O que você quer fazer hoje?\033[0m")
        
        escolha = input("\n1 — Cadastrar usuário \n2 — Cadastrar livro\n3 — Emprestar livro\n4 — Devolver livro\n5 — Listar usuários\n6 — Listar livros\n0 — Sair\n\033[36mDigite aqui: \033[0m")
        
        if escolha == "1":
            limpar_tela()
            add = "S"
            while add == "S":
                print("\n\033[35m-------Cadastro de Usuário-------\033[0m")
                ID = random.randint(100000, 999999)
                resultado = biblioteca.buscar_usuario_por_ID(ID)
                while resultado != None:
                    ID = random.randint(100000, 999999)
                    resultado = biblioteca.buscar_usuario_por_ID(ID)
                nome = input("Qual o nome do usuário? \nEscreva aqui: ")
                biblioteca.cadastrar_usuario(ID,nome)
                print(f"\033[36mSeja bem-vindo(a) {nome} seu ID é {ID}\033[0m")
                add = input("\033[36mQuer cadastrar outro usuário? (S / N): \033[0m")
                add = add.upper()

        if escolha == "2":
            limpar_tela()
            add = "S"

            while add == "S":
                print("\n\033[35m-------Cadastro de Livro-------\033[0m")
                titulo = input("\nQual o Título do seu livro?\nEscreva aqui: ")
                autor = input("\nQual o Autor do seu livro?\nEscreva aqui: ")
                ISBN = input("\nQual o ISBN do seu livro?\nEscreva aqui: ")
                
                genero = input("\nQual o gênero do seu livro?\nEscreva aqui: ")

                while True:
                    try:
                        ano = int(input("\nDe qual ano pertence o seu livro?\nEscreva aqui: "))
                        break
                    except ValueError:
                        print("\033[31mValor inválido! Digite apenas números.\033[0m")

                
                while True:
                    try:
                        quantidade = int(input("\nQuantos exemplares gostaria de adicionar?\nEscreva aqui: "))
                        break
                    except ValueError:
                        print("\033[31mValor inválido! Digite apenas números.\033[0m")
                
                biblioteca.adicionar_livros(titulo, autor, ano, genero, ISBN, quantidade)

                add = input("\033[36mQuer adicionar outro Livro? (S / N): \033[0m")
                add = add.upper()

        if escolha == "3":
            limpar_tela()
            add = "S"
            while add == "S":
                print("\033[35m-------Alugar Livro-------\033[0m")

                while True:
                    try:
                        id = int(input("Qual o seu ID? \nEscreva aqui: "))
                        break
                    except ValueError:
                        print("\033[31mValor inválido! Digite apenas números.\033[0m")

                
                isbn = input("Qual o ISBN do Livro?\nEscreva aqui: ")
                result = biblioteca.emprestar_livro(id, isbn)

                if result == 0:
                    print("\033[31mSem estoque\033[0m")
                    
                elif result == 1:
                    print("\033[31mUsuário não encontrado\033[0m")

                elif result == 2:
                    print("\033[31mLivro não encontrado\033[0m")

                elif result == 3:
                    print("\033[31mUsuário já está com esse livro alugado\033[0m")
                elif result == 4:
                    print("\033[32mLivro alugado com sucesso\033[0m")
                    print("\033[33mFique atento ao prazo de 2 meses para livros com até 200 páginas e 4 meses para livros acima disso\033[0m")
                add = input("\033[36mQuer alugar outro livro? (S / N): \033[0m")
                add = add.upper()


        if escolha == "4":
            limpar_tela()
            add = "S"
            while add == "S":
                print("\033[35m-------Devolver Livro-------\033[0m")

                while True:
                    try:
                        id = int(input("Qual o seu ID? \nEscreva aqui: "))
                        break
                    except ValueError:
                        print("\033[31mValor inválido! Digite apenas números.\033[0m ")

                isbn = input("Qual o ISBN do Livro?\nEscreva aqui: ")

                result = biblioteca.devolver_livro(id, isbn)

                if result == 0:
                    print("\033[31m Você não está com esse livro emprestado.\033[0m ")
                    
                elif result == 1:
                    print("\033[31mUsuário não encontrado\033[0m")

                elif result == 2:
                    print("\033[31m Livro não existe\033[0m ")

                elif result == 3:
                    print("\033[32mDevolução concluída\033[0m")


                add = input("\033[36mQuer devolver outro livro? (S / N): \033[0m")
                add = add.upper()

        if escolha == "5":
            limpar_tela()
            print("\033[35m-------Listar usuários-------\033[0m")
            result = biblioteca.listar_usuarios()
            if len(result) == 0:
                print("\033[31mNenhum usuário cadastrado...\033[0m")
            else:    
                for user in result:
                    print("ID:", user.ID, "Nome:", user.nome)

        if escolha == "6":
            limpar_tela()
            print("\033[35m-------Listar livros-------\033[0m")
            result = biblioteca.listar_livros()
            if len(result) == 0:
                print("\033[31mNenhum livro cadastrado...\033[0m")
            else:    
                for livro in result:
                    print("--------------------------------------")
                    print("Título:", livro.titulo)
                    print( "Autor:", livro.autor)
                    print( "Ano:", livro.ano)
                    print( "Gênero:", livro.genero)
                    print( "ISBN:", livro.ISBN)
                    print( "Quantidade em estoque:", livro.qntd_estoque)
                    print("--------------------------------------")

        if escolha == "0":
            limpar_tela()
            print("\033[32mAté a proxima\033[0m")
            break
