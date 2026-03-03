num1=int(input("Ingrese su primer numero: "))
num2=int(input("Ingrese su segundo numero: "))

if num1==num2:
    print("Los numeros son iguales")
elif num2 > num1:
    print(f"{num2} es mayor que {num1}")
else:
    print(f"{num1} es mayor que {num2}")