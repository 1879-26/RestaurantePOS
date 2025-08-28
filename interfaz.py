import tkinter as tk
from tkinter import messagebox
from logica import agregar_producto, calcular_total, generar_ticket

productos = {
    "Hamburguesa": 15.0,
    "Pizza": 25.0,
    "Ensalada": 10.0,
    "Bebida": 5.0
}

pedido = []

def agregar_al_pedido():
    producto = lista_productos.get(tk.ACTIVE)
    try:
        cantidad = int(entry_cantidad.get())
    except ValueError:
        messagebox.showerror("Error", "Cantidad inválida")
        return
    
    success, msg = agregar_producto(pedido, producto, cantidad, productos[producto])
    if not success:
        messagebox.showerror("Error", msg)
    actualizar_pedido()

def eliminar_del_pedido():
    """Elimina el producto seleccionado del pedido actual"""
    seleccion = lista_pedido.curselection()
    if not seleccion:
        messagebox.showwarning("Atención", "Selecciona un producto para eliminar")
        return
    
    index = seleccion[0]
    pedido.pop(index)  # elimina del pedido en memoria
    actualizar_pedido()  # refresca la lista

def actualizar_pedido():
    lista_pedido.delete(0, tk.END)
    total = calcular_total(pedido)
    for item in pedido:
        lista_pedido.insert(tk.END, f"{item['producto']} x{item['cantidad']} - S/ {item['precio']*item['cantidad']}")
    etiqueta_total.config(text=f"Total: S/ {total}")

def generar_cuenta():
    success, msg = generar_ticket(pedido)
    if success:
        messagebox.showinfo("Ticket generado", f"Ticket guardado en {msg}")
        pedido.clear()
        actualizar_pedido()
    else:
        messagebox.showerror("Error", msg)

def iniciar_app():
    global lista_productos, lista_pedido, entry_cantidad, etiqueta_total
    
    ventana = tk.Tk()
    ventana.title("Restaurante POS")
    ventana.geometry("650x500")   
    ventana.config(bg="#f4f4f4")
    
    # --- FRAME IZQUIERDO (Productos) ---
    frame_left = tk.Frame(ventana, bg="#f4f4f4", padx=20, pady=20)
    frame_left.pack(side="left", fill="y")
    
    tk.Label(frame_left, text="Productos", font=("Arial", 14, "bold"), bg="#f4f4f4").pack(pady=10)
    lista_productos = tk.Listbox(frame_left, width=25, height=10, font=("Arial", 11))
    for p in productos:
        lista_productos.insert(tk.END, p)
    lista_productos.pack(pady=10)
    
    tk.Label(frame_left, text="Cantidad", font=("Arial", 12), bg="#f4f4f4").pack(pady=5)
    entry_cantidad = tk.Entry(frame_left, width=10, font=("Arial", 12))
    entry_cantidad.pack(pady=5)
    
    tk.Button(frame_left, text="Agregar al pedido", font=("Arial", 12), bg="#4CAF50", fg="white",
              command=agregar_al_pedido).pack(pady=10, fill="x")
    
    # --- FRAME DERECHO (Pedido) ---
    frame_right = tk.Frame(ventana, bg="#ffffff", padx=20, pady=20, relief="solid", bd=1)
    frame_right.pack(side="right", fill="both", expand=True)
    
    tk.Label(frame_right, text="Pedido Actual", font=("Arial", 14, "bold"), bg="#ffffff").pack(pady=10)
    lista_pedido = tk.Listbox(frame_right, width=40, height=15, font=("Arial", 11))
    lista_pedido.pack(pady=10, fill="both", expand=True)
    
    # Botón eliminar
    tk.Button(frame_right, text="Eliminar producto", font=("Arial", 12), bg="red", fg="white",
              command=eliminar_del_pedido).pack(pady=5, fill="x")
    
    etiqueta_total = tk.Label(frame_right, text="Total: S/ 0", font=("Arial", 14, "bold"), bg="#ffffff", fg="blue")
    etiqueta_total.pack(pady=10)
    
    tk.Button(frame_right, text="Generar cuenta", font=("Arial", 13, "bold"), bg="#2196F3", fg="white",
              command=generar_cuenta).pack(pady=15, fill="x")
    
    ventana.mainloop()





