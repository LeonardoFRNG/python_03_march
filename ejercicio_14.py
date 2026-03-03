temp_actual=float(input("Ingrese la temperatura actual: "))

if temp_actual < 15:
    print(f"Hace frio, Temperatura actual: {temp_actual}°")
elif temp_actual > 28:
    print(f"Hace calor, Temperatura actual: {temp_actual}°")
    
else:
    print(f"Esta agradable el clima, Temperatura actual: {temp_actual}°")