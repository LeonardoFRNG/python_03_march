kilometros_recorridos =int(input("Ingrese los kilometros recorridos: "))
tiempo_viaje =int(input("Ingrese el tiempo de su viaje: "))

if tiempo_viaje < 10:
    print("Usted debe pagar: $5000")
elif tiempo_viaje > 10:
    precio_kilometro=800
    precio_final=precio_kilometro*kilometros_recorridos
    print(f"Usted debe pagar: {precio_final}")