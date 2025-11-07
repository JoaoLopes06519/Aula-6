

tipoinstalacao = str(input("Qual é o tipo de instalação, Residencial (R), Comercial (C) ou Industtrial (I)?"))

kWh = float(input("Quantos kWh foram consumidos?"))

if tipoinstalacao == "R":
     if kWh < 500:
        Dinheirogasto = kWh * 0,4
        print(round(Dinheirogasto, 2))
     else:
        Dinheirogasto2 = kWh * 0,65
        print(round(Dinheirogasto2, 2))


elif tipoinstalacao == "C":
     if kWh <= 1000:
         Dinheirogasto3 = kWh * 0,55
         print(round(Dinheirogasto3, 2))
     else:
         Dinheirogasto4 = kWh * 0,60
         print(round(Dinheirogasto4, 2))


elif tipoinstalacao == "I":
    if kWh <= 5000:
        Dinheirogasto5 = kWh * 0,55
        print(round(Dinheirogasto5, 2))
    else:
        Dinheirogasto6 = kWh * 0,6
        print(round(Dinheirogasto6, 2))


else:
    print("Tipo de instalação inválido.")



