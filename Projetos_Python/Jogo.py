import json
import random

f = open("words.json", encoding="utf8")

words = json.load(f)
print(words.keys())
choise_c = random.choice(list ( words.keys() ))

print("Sejá Bem-Vindo(a) ao jogo do Adrian!")
print("#####################################")
    
n_choices = 5
win = False

while n_choices > 0 and win is not True:
    print ("dica:" + words[choise_c])
    awser_user = input("Data: DD-MM-AAAA\n")

    if len(awser_user) != 8:
        print("Erro na entrada! Deve conter 8 digitos..")
        continue

    if awser_user.isdigit():
        check = []
        pontuation = 0
        for (i) in range(8):
            if awser_user[i] ==choise_c[i]:
                check.append("Acertou!")
                pontuation = pontuation + 1
            else:
                check.append("Errou..")

        print("Resposta: \n")
        print("|".join[check])
        print(" |".join[awser_user])
        print("####################")

        if pontuation == 8:
            win == True
    else:
        print("Erro na entrada! Apenas datas serão aceitas..")
        continue

    n_choices = n_choices - 1

if win == True:
    print("Vitoria!")
else:
    print("Derrota..")
    print("A resposta era: " + choise_c)