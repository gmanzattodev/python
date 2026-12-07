# Comando Print e input
temperatura = 25
ventilador = "Desligado"
comando = input("Digite 1 para ligar e 0 para desligar: ")


if comando == "1":
    ventilador = "Ligado"
    temperatura = temperatura - 3
elif comando == "0":
    ventilador = "Desligado"
    temperatura = temperatura + 2
else:
    print("Comando invaido")



print(f"Temperatura: {temperatura} *C")
print("Ventilador: ", ventilador)