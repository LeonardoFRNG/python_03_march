print ("===SISTEMA DE VENTAS RIWITECH===")

nombre_cliente= input ("Ingrese el nombre del cliente: ")
vip= input("¿El cliente es VIP (si/no)?")

if vip.lower() == "si":
    es_vip = True
    print("cliente VIP confirmado ✅")
else:
    es_vip = False
    print("cliente normal")
    
subtotal = 0


while True:
    producto = input("Ingrese el nombre del producto (o escriba 'salir')")
    
    if producto.lower() == "salir":
        break
    precio = float(input("Ingrese el precio del producto: "))
    
    subtotal += precio
    
    print(f"Subtotal actual: ${subtotal}")
    
    if es_vip:
        descuento = subtotal * 0.10
        total = subtotal - descuento
        print(f"Total a pagar: ${total}")
    else:
        total = subtotal
        
    print(f"Total a pagar: ${total}")
    print("Gracias por su compra.")