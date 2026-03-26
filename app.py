print()
print()
print()

#Aprendi que posso utilizar essa função de hashtag para me orientar
#Aqui eu começo dando as boas vindas ao programa

print( "=============================" )
print("Boas vindas ao meu pequeno projeto!")
print( "=============================" )

print()
print()
print()

#Primeira solicitação de dados

nome = input("(A lenda, majestade, cérebro de nós tudo, ou... seu nome mesmo) Como você gostaria de ser chamado?" )

print()
print()
print()

print("Se assim deseja...")
print("Olá " + nome + ", é um praze ter você auqui!")

print()
print()
print()

#Segunda solicitação de dados

idade = input("qual a sua idade?")

print()
print()
print()

print("Então vamos lá...")
print( nome + " tem " + idade + " anos, e quer utilizar o SECOND BRAIN")

print()
print()

print( nome + ", o que você deseja fazer?")

print()
print()

registros = []

#Aqui apresento o menu
#Preciso entender melhor o uso do "while true"

print()
while True:
 print("1 - Cadastrar registro")
 print("2 - Ver Meu Perfil")
 print("3 - Sair")
 print()
 print()

#Terceira solicitação de dados

 opcao = input( "Digite o número da opção desejada = " )

 print()
 print()

#Primeira vez utilizando if

 if opcao == "1":
    print("Iniciando procedimento de cadastro.")
    print()

    print("Qual o tipo?")
    print(" 1 - livro")
    print(" 2 - Curso")
    print(" 3 - Treino")
    print(" 4 - Estudo")
    print()

    opcao_tipo = input("Digite o Número = ")
    if opcao_tipo == "1":
       tipo = " livro "
    elif opcao_tipo == "2":
       tipo = " Curso "
    elif opcao_tipo == "3":
       tipo = " Treino "  
    elif opcao_tipo == "4":
       tipo = " Estudo "
    else:
       tipo = " Desconhecido "
    
    print("Tipo escolhido: " + tipo)
    print()

    #Quarta colicitação de dados

    titulo = input("Qual o título?")
    print()
    print("Tipo: " + tipo)
    print("Título: " + titulo)
    
    print()

    #Quinta solicitação de dados

    autor = input("Qual o(a) autor(a)?")
    print()

    print("Tipo: " + tipo)
    print("Título: " + titulo)
    print("Autor(a):" + autor)
    print()

    #Quinta solicitação de dados

    print("Qual a categoria do conteúdo adicionado?")
    print()
    print("1 - Tecnologia")
    print("2 - Saúde")
    print("3 - Filosofia")
    print("4 - Matemática")
    print("5 - História")
    print("6 - Literatura")
    print("7 - Finanças")
    print("8 - Desenvolvimento Pessoal")
    print("9 - Psicologia")
    print("10 - Produtividade")
    print()

    opcao_cat = input("Digite o número = ")

    if opcao_tipo == "1":
       categoria = " Tecnologia "
    elif opcao_tipo == "2":
       categoria = " Saúde "
    elif opcao_tipo == "3":
       categoria = " Filosofia "  
    elif opcao_tipo == "4":
       categoria = " Matemática "
    if opcao_tipo == "5":
       categoria = " História "
    elif opcao_tipo == "6":
       categoria = " Literatura "
    elif opcao_tipo == "7":
       categoria = " Finanças "  
    elif opcao_tipo == "8":
       categoria = " Desenvolvimento Pessoal "
    elif opcao_tipo == "9":
       categoria = " Psicologia "  
    elif opcao_tipo == "10":
       categoria = " Produtividade "
    else:
       categoria = " Outra "

    print()
    print("Tipo: " + tipo)
    print("Título: " + titulo)
    print("Autor(a):" + autor)
    print("Categoria:" + categoria)
    print()

    nova_ficha =  {
       "tipo" : tipo,
       "titulo" : titulo,
       "autor" : autor,
       "categoria" : categoria
    }
    
    registros.append (nova_ficha)
    print("Registro adicionado com sucesso!")
    print()
 elif opcao == "2":
    print( "Abrindo o seu perfil")
    print()
    print( "Seu Perfil:")
    for r in registros:
       print("- " + r["tipo"] + "|" + r["titulo"] + "|" + r["autor"] + "|" + r["categoria"])
    print()
    print("Total:" + str (len(registros)) + " registro(s)" )
    print()
    print()
 elif opcao == "3":     
    print( "Saindoooo......")
    break
 else:
    print(" Opção inválida! Digite 1, 2 ou 3.")
print()
print()
