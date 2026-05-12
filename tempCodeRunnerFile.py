minutos = int(input("Ingrese minutos a convertir: "))

horas = minutos // 60
minutos_restantes = minutos% 60

print(f"{minutos} = a {horas} horas y { minutos_restantes}")