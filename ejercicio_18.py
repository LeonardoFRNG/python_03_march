ancho=int(input("Ingrese el ancho de su cuarto: "))
largo=int(input("Ingrese el largo de su cuarto: "))

area = ancho * largo

if area < 12:
    print(f"Su cuarto es pequeño y su area es de: {area}m2")
elif area >=12 >=20:
    print(f"Su cuarto es mediano y su area es de: {area}m2")
else:
    print(f"Su cuarto es grande y su area es de: {area}m2")
    