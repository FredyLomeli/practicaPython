lista_frutas = []
bandera = "si"
while bandera == "si":
    n = input("Ingrese el nombre del producto: ")
    p = float(input("Ingrese el precio del producto: "))
    c = int(input("Ingrese la cantidad del producto: "))
    fruta = {
        "nombre" : n,
        "precio" : p,
        "cantidad" : c
    }
    lista_frutas.append(fruta)
    bandera = input("¿Desea ingresar otro producto? (si/no): ").lower()

print("=======================================================")
print("=               SUPER MERCADO ALFREDO                 =")
print("=======================================================")
print("=  Producto  | Cantidad | Precio Unitario |   Total   =")
print("-------------------------------------------------------")
for fruta in lista_frutas:
    print(f"-{fruta['nombre']:<12}|{fruta['cantidad']:<10}|{fruta['precio']:<17}|{fruta['cantidad'] * fruta['precio']:<11}-")
