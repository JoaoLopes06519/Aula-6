anodenascimento = int(input("Em que ano nasceu o atleta?"))

idade = 2025 - anodenascimento

if idade <= 9:
    print("O atleta está na base mirim.")
elif 10 <= idade <= 14:
    print("O atleta está na base infantil.")
elif 15 <= idade <= 19:
    print("O atleta está na base júnior.")
elif 20 <= idade <= 25:
    print("O atleta está na base sénior")
else:
    print("O atleta está na base master.")