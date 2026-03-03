precio_producto=int(input("Ingrese el precio del producto: "))

descuento = precio_producto * 0.10
precio_final = precio_producto - descuento

if precio_producto > 100.000:
    print(f"Usted tiene un descuento del 10% y su total es de {int(precio_final)}")
else:
    print(f"Usted no obtuvo ningun descuento, y su total es de {precio_final}")