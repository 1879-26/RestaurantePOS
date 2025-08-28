# logica.py

def agregar_producto(pedido, producto, cantidad, precio):
    """Agrega un producto al pedido con manejo de errores"""
    try:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0")
        pedido.append({"producto": producto, "cantidad": cantidad, "precio": precio})
        return True, "Producto agregado correctamente."
    except Exception as e:
        return False, str(e)


def calcular_total(pedido):
    """Calcula el total del pedido"""
    return sum(item["cantidad"] * item["precio"] for item in pedido)


def generar_ticket(pedido):
    """Genera un ticket en formato texto y lo guarda en data/"""
    import os
    if not pedido:
        return False, "El pedido está vacío."
    
    os.makedirs("data", exist_ok=True)
    total = calcular_total(pedido)
    nombre_archivo = f"data/ticket_{len(os.listdir('data')) + 1}.txt"
    
    try:
        with open(nombre_archivo, "w") as f:
            f.write("----- TICKET DE VENTA -----\n")
            for item in pedido:
                f.write(f"{item['producto']} x{item['cantidad']} - S/ {item['precio']*item['cantidad']}\n")
            f.write(f"\nTotal: S/ {total}\n")
            f.write("----------------------------\n")
        return True, nombre_archivo
    except Exception as e:
        return False, str(e)


