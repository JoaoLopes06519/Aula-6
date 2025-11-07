distancia = float(input("Qual é a distância em Km?"))

meiodetransporte = str(input("Qual é o meio de transporte que vai usar?"))

pessoas = int(input("Quantas pessoas vão nessa viagem?"))

if meiodetransporte == "Carro":
    custototal = distancia * 0,50

elif meiodetransporte == "Comboio":
    custototal2 = distancia * 0,30

elif meiodetransporte == "Avião":
    custototal3 = distancia * 1

else:
    print("Meio de transporte inválido.")


if pessoas >5