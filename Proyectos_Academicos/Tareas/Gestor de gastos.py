gastos = []
CATEGORIAS = ["Comida", "Transporte", "Ocio", "Otros"]

def elegir_categoria():
    print("Categorías disponibles:")
    for numero, cat in enumerate(CATEGORIAS, start=1):
        print(f"{numero}. {cat}")
    
    while True:
        try:
            opcion = int(input("Elige el número de categoría: "))
            if 1 <= opcion <= len(CATEGORIAS):
                return CATEGORIAS[opcion - 1]
            else:
                print(f"Opción inválida. Elige un número entre 1 y {len(CATEGORIAS)}.")
        except ValueError:
            print("Por favor, ingresa un número válido.")

def agregar_gasto(lista_gastos):
    descripcion = input("Descripción del gasto: ")
    while True:
        try:
            monto = float(input("Monto del gasto: "))
            if monto <= 0:
                print("El monto no puede ser negativo. Por favor, ingrese un monto válido.")
            else:    
                break
        except ValueError:
            print("Por favor, ingrese un monto válido.")
    categoria = elegir_categoria()
    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    lista_gastos.append(gasto)
    print("Gasto agregado exitosamente.")


def ver_gastos(lista_gastos):
    if len(lista_gastos) == 0:
        print("No hay gastos registrados.")
        return
    print("Lista de gastos:")
    for numero, gasto in enumerate(lista_gastos, start=1):
        print(f"{numero}. {gasto['descripcion']} - ${gasto['monto']:.2f} ({gasto['categoria']})")


def filtrar_por_categoria(lista_gastos):
    if len(lista_gastos) == 0:
        print("No hay gastos registrados.")
        return
    categoria_buscada = elegir_categoria()
    encontrado = False
    for gasto in lista_gastos:
        if gasto["categoria"] == categoria_buscada:
            print(f"{gasto['descripcion']} - ${gasto['monto']:.2f} ({gasto['categoria']})")
            encontrado = True
    if not encontrado:
        print(f"No se encontraron gastos en la categoría '{categoria_buscada}'.") 

def resumen_total(lista_gastos):
    if len(lista_gastos) == 0:
            print("No hay gastos registrados.")
            return
    total_general = 0
    total_por_categoria = {}
    for gasto in lista_gastos:
        total_general += gasto["monto"]
        cat = gasto["categoria"]
        if cat in total_por_categoria:
            total_por_categoria[cat] += gasto["monto"]
        else:
            total_por_categoria[cat] = gasto["monto"]
    print(f"\n===RESUMEN DE GASTOS===")
    print(f"Total general: ${total_general:.2f}")
    for categoria, subtotal in total_por_categoria.items():
        print(f"* {categoria}: ${subtotal:.2f}")



while True:
    print("---Gestor de Gastos---")
    print("1. Agregar gasto")
    print("2. Ver todos los gastos")
    print("3. Filtrar gastos por categoría")
    print("4. Resumen total de gastos")
    print("5. Salir")

    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 5:
                break
            else:
                print("Opción inválida. Por favor, seleccione una opción válida del menú.")
        except ValueError:
            print("Por favor, ingrese una opcion de la lista.")

    if opcion == 1:
        agregar_gasto(gastos)
    elif opcion == 2:
        ver_gastos(gastos)
    elif opcion == 3:
        filtrar_por_categoria(gastos)
    elif opcion == 4:
        resumen_total(gastos)        
    elif opcion == 5:
        print("Saliendo del gestor de gastos.")
        break

    if opcion != 5:
        input("\nPresiona Enter para volver al menú principal...")