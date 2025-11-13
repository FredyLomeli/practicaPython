nombre = []
cantidad = []
precio = []
bandera = "si"
while bandera == "si":
    n = input("Ingrese el nombre del producto: ")
    p = float(input("Ingrese el precio del producto: "))
    c = int(input("Ingrese la cantidad del producto: "))
    nombre.append(n)
    precio.append(p)
    cantidad.append(c)
    bandera = input("¿Desea ingresar otro producto? (si/no): ").lower()

print("=======================================================")
print("=               SUPER MERCADO ALFREDO                 =")
print("=======================================================")
print("=  Producto  | Cantidad | Precio Unitario |   Total   =")
print("-------------------------------------------------------")
for i in range(len(nombre)):
    print(f"-{nombre[i]:<12}|{cantidad[i]:<10}|{precio[i]:<17}|{cantidad[i] * precio[i]:<11}-")
