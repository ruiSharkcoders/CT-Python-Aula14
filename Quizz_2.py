"""Desenvolva um pequeno jogo de perguntas e respostas (Quizz). 

O programa deve:
    Ter uma lista de perguntas e uma lista correspondente de respostas.
    Sortear uma pergunta aleatória que ainda não tenha sido respondida.
    Usar o método .title() para garantir que a resposta do utilizador seja aceite mesmo que ele 
    escreva com letras minúsculas.
    
    y.title() faz com que a 1 letra da palavra "y" fique maiúscula
    lista.append(x) adiciona o x a minha lista

    Somar 250 mil euros por cada acerto e encerrar o jogo imediatamente se o utilizador errar."""




from random import randint

p1 = 'Qual o feminino de Leão? '
p2 = 'Qual o feminino de Elefante? '
p3 = 'Qual o feminino de João? '
p4 = 'Qual o feminino de Gato? '

pergunta = [p1,p2,p3,p4]
res = ['Leoa','Elefanta','Joana','Gata']
lista_auxiliar = []
errou = False

soma = 0

while errou == False:
    x = randint(0,3)

    if soma == 1000:
        print("Ganhaste")
        break

    if x not in lista_auxiliar:
        resposta = input(pergunta[x])
        lista_auxiliar.append(x)
        if resposta.title() == res[x]:
            print("Acertaste!")
            soma += 250
        else:
            errou = True



















