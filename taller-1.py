""" 1. Calculadora de edad: Pide al usuario su año de nacimiento y calcula su
edad actual. """

anoActual = 2026
anoNacimiento = int(input("Ingrese el año de nacimiento: "));

resultado = anoActual - anoNacimiento;

print(f"Tu edad es: {resultado}");


""" 2. Calculadora de IMC: Solicita al usuario su peso y altura, luego calcula su
Índice de Masa Corporal (IMC). """

peso = float(input("Ingrese su peso: "));
altura = float(input("Ingrese su altura: "));

imc = peso / (altura * altura);

print(f"Tu IMC es: {imc}");


""" 3. Calculadora de descuento: Escribe un programa que solicite al usuario que
ingrese el precio de un producto y el porcentaje de descuento aplicado.
Calcula el precio final después del descuento y muestra el resultado en
pantalla. """

precioProducto = float(input("Ingrese precio del producto: "));
descuentoProducto = int(input("Ingrese descuento del producto: "));

precioFinal = precioProducto - (precioProducto * descuentoProducto / 100)

print(f"Precio total con descuento es: {precioFinal}");


""" 4. Calculadora para pagar la cuenta: Escribe un programa que pida el valor
total de la cuenta, el porcentaje de propina que se desea dar, y la cantidad
de personas, luego calcula el total por persona a pagar e informa al usuario. """

totalCuenta = float(input("Ingresa el total de la cuenta: "))
porcentajePropina = int(input("Ingrese el porcentaje de la propina: "))
cantidadPersonas = int(input("Ingrese la cantidad de personas: "))

totalPagar = totalCuenta + (totalCuenta * porcentajePropina / 100)
totalPersona = totalPagar / cantidadPersonas

print(f"Total de la cuenta es: {totalPagar} a cada persona le toca pagar {totalPersona}")

#########################################################################################

""" 1. Calculadora de horas trabajadas: Pide al usuario el salario por hora y el
número de horas trabajadas en una semana. Calcula el salario semanal,
teniendo en cuenta que las horas extras se pagan al doble del salario por
hora. """

salarioHora = float(input("Ingrese salario por hora: "))
horasSemana = int(input("Ingrese las horas trabajadas en una semana: "))
horasExtra = int(input("Ingrese horas extra trabajadas en la semana: "))

salarioNormal = salarioHora * horasExtra
salarioExtra = horasExtra * (salarioHora *2)

totalSalario = salarioNormal + salarioExtra

print(f"Total salario es: {totalSalario}")


""" 2. Calculadora de Horas y Minutos: Desarrolla un programa que convierta un
número entero de minutos en horas y minutos. El usuario ingresará la
cantidad total de minutos y el programa calculará cuántas horas y minutos
corresponden. Utiliza los operadores de división entera y módulo para
realizar los cálculos. """

minutos = int(input("Ingrese minutos a convertir: "))

horas = minutos // 60
minutos_restantes = minutos% 60

print(f"{minutos} = a {horas} horas y { minutos_restantes} minutos")


""" 3. Día de la Semana: Crea un programa que determine el día de la semana
correspondiente a un número dado del 1 al 7. Por ejemplo, el número 1
podría representar el lunes, el número 2 el martes, y así sucesivamente.
Utiliza los operadores módulo y división entera para asegurarte de que el
número ingresado esté en el rango correcto y calcule el día de la semana
correspondiente.
 """

numero = int(input("Ingrese un número del 1 al 7: "))

numero = numero % 7

if numero == 1:
    print("Lunes")
elif numero == 2:
    print("Martes")
elif numero == 3:
    print("Miercoles")
elif numero == 4:
    print("Jueves")
elif numero == 5:
    print("Viernes")
elif numero == 6:
    print("Sabado")
elif numero == 7:
    print("Domingo")
else:
    print("El número no corresponde a ningún día de la semana")