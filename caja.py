# Caja registradora - Autónomo 2
# Este código sigue el diagrama de flujo hecho en Raptor

print("Bienvenido a la caja registradora")

total = 0
seguir = "s"

# Bucle: se repite mientras el cajero siga agregando productos
while seguir != "n":
    cantidad = int(input("Ingrese la cantidad: "))
    precio = float(input("Ingrese el precio del producto: "))
    total = total + precio * cantidad
    seguir = input("¿Agregar otro producto? (s/n): ")

# Se calcula el total con el IVA del 15 %
totalPagar = total * 1.15
print("El total a pagar (con IVA) es:", totalPagar)

pago = float(input("Ingrese el dinero con el que paga: "))

# Condicional: revisa si el dinero alcanza
if pago >= totalPagar:
    cambio = pago - totalPagar
    print("Su cambio es:", cambio)
else:
    print("Dinero insuficiente. Faltan:", totalPagar - pago)