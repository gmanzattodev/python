

temperatura = 25
ventilador = "Desligado"
lanterna = "Desligado"
nivelLanterna = 0
combustivel = 100
motor = "Desligado"

while True:
    print("\nComandos: ")
    print("1 - Ligar")
    print("0 - Desligar")
    print("2 - simular")
    print("3 - Consultar")
    print("sair - encerrar")
    print("4 - ligar Lanterna")
    print("5 - Desligar lanterna")
    print("6 - Ligar motor")
    print("7 - Desligar Motor")
    print("8 - simular combustivel")

    comando = input("Comando: ")

    if comando == "1":
        ventilador = "Ligado"
        
    elif comando == "0":
        ventilador = "Desligado"
    elif comando == "2":
        print("Consultando....")
        if ventilador == "Ligado":
            temperatura = temperatura - 3
        elif ventilador == "Desligado": 
            temperatura = temperatura + 2
    elif comando == "3":
        print("===== Painel da kombi =====")
        print(f"Temperatura: {temperatura}")
        print(f"Ventilador: {ventilador}")
        print(f"Lanterna: {lanterna}")
        print(f"Nivel da Lanterna: {nivelLanterna}")
        print("Motor: ", motor)
        print(f"Combustivel: {combustivel} \n\n")
    elif comando == "sair":
        break
    elif comando == "4":
        lanterna = "Ligado"
        temperatura -= 6
        ventilador = "Ligado"

        print("\n=== nivel da Lanterna ===")
        print("1 - Baixo")
        print("2 - Médio")
        print("3 - Alto")
        nivel = int(input("Digite nivel da lanterna: "))

        if nivel == 1:
            nivelLanterna = 1
        elif nivel == 2:
            nivelLanterna = 2
        elif nivel == 3:
            nivelLanterna = 3
    elif comando == "5":
        lanterna = "Desligada"
    elif comando == "6":
        if combustivel > 0:
            motor = "ligado"
    elif comando == "7":
        motor = "Desligado"
    elif comando == "8":
        if motor == "ligado":
            combustivel = combustivel * 0.95
    else: 
        print("Comando invalido")

    if combustivel <= 0:
        motor = "Desligado"
        combustivel = 0
        print("Combustivel esgotado!")

