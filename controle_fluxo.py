### Problema

# Você está desenvolvendo um programa para monitorar a temperatura de uma máquina. O sistema recebe a temperatura 
# atual da máquina e precisa verificar se existe risco de superaquecimento.
# A regra é:

# - se a temperatura for **80 °C ou maior**, deve ser exibido um alerta;

#py controle_fluxo.py

# temperatura = int(input("Qual a temperatura em graus celsius."))

# if temperatura >= 80:
#     print("ALERTA: Alta temperatura!")
# else:
#     print("Temperatura normal")   
#---------------------------------------------


temperatura = int(input("Digite a temperatura da maquina: "))

while temperatura < 80:
    
    print("Monitorando equipamento ", "Temperatura")
    temperatura += 5

print("Temperatura elevada!")