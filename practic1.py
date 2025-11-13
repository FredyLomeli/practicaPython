# Declaracion de variables
numero_tabla = 0
# Entrada de datos
print("Bienvenido al sistema que calcula cualquier tabla de multiplicar")
numero_tabla = int(input("Ingrese el numero de la tabla que desea calcular:"))
# Validacion de datos y proceso 
if(numero_tabla < 1 or numero_tabla > 10):
    print("Error: El numero de la tabla debe estar entre 1 y 10")
elif(numero_tabla == 1):
    print("Apoco no te la sabes?")
elif(numero_tabla == 7):
    print("Esa es la mas dificil, no me la se bien.")
else:
    print("Tabla de multiplicar del numero:", numero_tabla)
    # Impresion de tabla de multiplicar
    for i in range(1, 11):
        print(numero_tabla,"x",i," =",numero_tabla * i)
    print("Gracias por utilizar el sistema")  
