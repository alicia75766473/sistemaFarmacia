# --- VENTAS DE LA FARMACIA---
clientes = {}
productos = {}
ventas = []

# --- CRUD Clientes ---
def agregar_cliente():
    dni = input("DNI del cliente: ")
    nombre = input("Nombre del cliente: ")
    clientes[dni] = {"nombre": nombre}
    print("Cliente agregado correctamente.")

def ver_clientes():
    for dni, datos in clientes.items():
        print(f"DNI: {dni} | Nombre: {datos['nombre']}")

def editar_cliente():
    dni = input("DNI del cliente a editar: ")
    if dni in clientes:
        nombre = input("Nuevo nombre: ")
        clientes[dni]["nombre"] = nombre
        print("Cliente actualizado.")
    else:
        print("Cliente no encontrado.")

def eliminar_cliente():
    dni = input("DNI del cliente a eliminar: ")
    if dni in clientes:
        del clientes[dni]
        print("Cliente eliminado.")
    else:
        print("Cliente no encontrado.")

# --- CRUD Productos ---
def agregar_producto():
    codigo = input("Código del producto: ")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    stock = int(input("Stock inicial: "))
    productos[codigo] = {"nombre": nombre, "precio": precio, "stock": stock}
    print("Producto agregado correctamente.")

def ver_productos():
    for cod, datos in productos.items():
        print(f"Código: {cod} | Nombre: {datos['nombre']} | Precio: S/. {datos['precio']} | Stock: {datos['stock']}")

def editar_producto():
    codigo = input("Código del producto a editar: ")
    if codigo in productos:
        nombre = input("Nuevo nombre: ")
        precio = float(input("Nuevo precio: "))
        stock = int(input("Nuevo stock: "))
        productos[codigo] = {"nombre": nombre, "precio": precio, "stock": stock}
        print("Producto actualizado.")
    else:
        print("Producto no encontrado.")

def eliminar_producto():
    codigo = input("Código del producto a eliminar: ")
    if codigo in productos:
        del productos[codigo]
        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")

# --- Registro de Ventas ---
def registrar_venta():
    dni = input("DNI del cliente: ")
    if dni not in clientes:
        print("Cliente no encontrado.")
        return
    
    items = []
    total = 0

    while True:
        codigo = input("Código del producto (o 'fin' para terminar): ")
        if codigo == "fin":
            break
        if codigo not in productos:
            print("Producto no encontrado.")
            continue
        cantidad = int(input("Cantidad: "))
        if cantidad > productos[codigo]["stock"]:
            print("Stock insuficiente.")
            continue
        productos[codigo]["stock"] -= cantidad
        subtotal = productos[codigo]["precio"] * cantidad
        items.append({
            "codigo": codigo,
            "nombre": productos[codigo]["nombre"],
            "cantidad": cantidad,
            "precio_unitario": productos[codigo]["precio"],
            "subtotal": subtotal
        })
        total += subtotal

    venta = {
        "cliente_dni": dni,
        "cliente_nombre": clientes[dni]["nombre"],
        "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": items,
        "total": total
    }
    ventas.append(venta)
    emitir_boleta(venta)

# --- Emitir Boleta ---
def emitir_boleta(venta):
    print("\n--- BOLETA DE VENTA ---")
    print(f"Cliente: {venta['cliente_nombre']} - DNI: {venta['cliente_dni']}")
    print(f"Fecha: {venta['fecha']}")
    print("-" * 30)
    for item in venta["items"]:
        print(f"{item['nombre']} x{item['cantidad']} @ S/. {item['precio_unitario']} = S/. {item['subtotal']:.2f}")
    print("-" * 30)
    print(f"TOTAL: S/. {venta['total']:.2f}")
    print("------------------------------")

# --- Menú Principal ---
def menu():
    while True:
        print("""
------ MENÚ PRINCIPAL ------
1. CRUD Clientes
2. CRUD Productos
3. Registrar Venta
4. Ver Productos
5. Ver Clientes
6. Salir
""")
        op = input("Seleccione una opción: ")
        if op == "1":
            menu_crud_clientes()
        elif op == "2":
            menu_crud_productos()
        elif op == "3":
            registrar_venta()
        elif op == "4":
            ver_productos()
        elif op == "5":
            ver_clientes()
        elif op == "6":
            break
        else:
            print("Opción inválida.")

def menu_crud_clientes():
    while True:
        print("""
-- CRUD CLIENTES --
1. Agregar Cliente
2. Ver Clientes
3. Editar Cliente
4. Eliminar Cliente
5. Volver
""")
        op = input("Opción: ")
        if op == "1":
            agregar_cliente()
        elif op == "2":
            ver_clientes()
        elif op == "3":
            editar_cliente()
        elif op == "4":
            eliminar_cliente()
        elif op == "5":
            break

def menu_crud_productos():
    while True:
        print("""
-- CRUD PRODUCTOS --
1. Agregar Producto
2. Ver Productos
3. Editar Producto
4. Eliminar Producto
5. Volver
""")
        op = input("Opción: ")
        if op == "1":
            agregar_producto()
        elif op == "2":
            ver_productos()
        elif op == "3":
            editar_producto()
        elif op == "4":
            eliminar_producto()
        elif op == "5":
            break

# --- Ejecutar Programa ---
menu()