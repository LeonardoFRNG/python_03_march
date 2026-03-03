sueldo_persona=int(input("Ingrese su salario: "))

if sueldo_persona < 1500000:
    print("Usted no paga impuestos, y su salario es de: ", sueldo_persona)
    
elif sueldo_persona >= 1500000 >=3000000:
    
    impuesto1=sueldo_persona * 0.5
    salario_neto1= sueldo_persona - impuesto1
    print(f"Usted debe de pagar 5% de impuestos y su salario es de: {salario_neto1}")
    
elif sueldo_persona > 3000000:
    impuesto2 = sueldo_persona * 0.10
    salario_neto2 = sueldo_persona - impuesto2
    
    print(f"Usted debe pagar 10% de impuestos y su salario es de: {salario_neto2}")