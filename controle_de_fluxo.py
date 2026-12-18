#operadores de comparação
# == , => , =<, !=, <, >, 
# py controle_de_fluxo.py

#print (10 == 10)
#print (10 != 10)
#print (10 > 10)
#print (10 < 11)
#print (10 <= 15)
#print (10 >= 15)
#print("10" == "dez")

#-----------------------------------
#Condicionais
#if else elif
# print (boo(1))

# if 10 != 10 :
# #         print("Entrou no if.") #indentação

# # elif 10 == 10 :
# #         print("Entrou no elif!")

# # else:
# #         print("Entre no else.") 

#cinema e o filme é para maiores 18 anos
#se tiver 18 anos, pode entrar
#se não tiver 18 anos, somente com acompanhante
#não pode entrar
# py controle_de_fluxo.py
idade = 18
acompanhante = True

if idade >=18 :
        print("Liberado sem acompanhante")

elif acompanhante == True :

        print("Somente com acompanhante")

else:
    print("Não pode entrar!")
