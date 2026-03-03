nota_1=float(input("Ingrese su primera nota: "))
nota_2=float(input("Ingrese su segunda nota: "))
nota_3=float(input("Ingrese su tercera nota: "))

promedio = nota_1 + nota_2 + nota_3 / 3

if promedio <= 55:
    print(f"Usted desaprobo, y su promedio es de: {promedio} ")
elif promedio >55 >59:
    print(f"Usted debe de ir a habilitacion y su promedio es de: {promedio}")
else:
    print(f"Usted aprobo, y su promedio es de: {promedio} ")