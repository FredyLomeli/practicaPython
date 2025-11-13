# Declaración de variables
bandera = 0
numero1 = 0
numero2 = 0
# funciones de operaciones
def sumar():
    print("El resultado de la suma es:", numero1 + numero2)
def restar():
    print("El resultado de la resta es:", numero1 - numero2)
def multiplicar():
    print("El resultado de la mutiplicación es:", numero1 * numero2)
def dividir():
    print("El resultado de la división es:", numero1 / numero2)
# Entrada de datos y menú
print("Bienvenido a tu calculadora de favorita")
while bandera != 5:
    print("Listado de opciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    bandera = int(input("Selecciona del 1 al 5 : "))
    if bandera >= 1 and bandera <= 4:
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))
    if(bandera == 1):
        sumar()
    elif(bandera == 2):
        restar()
    elif(bandera == 3):
        multiplicar()
    elif(bandera == 4):
        dividir()
    elif(bandera == 5):
        print("Gracias por utilizar la calculadora")
    else:
        print("Error: Opcion no valida, intente de nuevo")
