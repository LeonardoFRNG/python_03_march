precio_producto=int(input("Ingrese el precio de su producto: "))

iva = precio_producto * 0.19

subtotal = precio_producto + iva

print(f"su IVA es de: {int(iva)} Su total es de: {int(subtotal)} ")