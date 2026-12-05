

def obtener_datos_prestamo():
    while True:
        try:
            monto_str = input("Ingrese el monto del préstamo en pesos mexicanos: ")
            mlimpio = monto_str.replace("$", "").replace(",", "").strip()
            monto_prestamo = float(mlimpio)
            if monto_prestamo <= 0:
                print("El monto del préstamo debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Ingrese un número válido (con o sin el signo $).")

    while True:
        try:
            interes_str = input("Ingrese la tasa de interés anual (en porcentaje): ")
            ilimpio = interes_str.replace("%", "").strip()
            interes_anual = float(ilimpio)
            if interes_anual <= 0:
                print("La tasa de interés debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Ingrese un número válido (con o sin el signo %).")

    while True:
        entrada = input("Ingrese el tiempo del préstamo en meses: ")
        tmlimpio = entrada.lower().replace("meses", "").replace("mes", "").strip()
        try:
            tiempo_prestamo = int(tmlimpio)
            if tiempo_prestamo <= 0:
                print("El tiempo del préstamo debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero válido.")

    interes_mensual = (interes_anual / 100) / 12
    return monto_prestamo, interes_mensual, tiempo_prestamo


def calcular_tabla_amortizacion(monto, interes, tiempo):
    cuota_mensual = monto * interes / (1 - (1 + interes) ** -tiempo)
    saldo_pendiente = monto
    tabla = []

    encabezado = f"{'Mes':>4} | {'Cuota':>12} | {'Interés':>12} | {'Abono a Capital':>16} | {'Saldo Restante':>15}"
    separador = "-" * len(encabezado)
    tabla.append(encabezado)
    tabla.append(separador)

    tabla.append(f"{0:>4} | {0.0:>12,.2f} | {0.0:>12,.2f} | {0.0:>16,.2f} | {saldo_pendiente:>15,.2f}")

    for mes in range(1, tiempo + 1):
        intereses_mes = saldo_pendiente * interes
        abono_capital = cuota_mensual - intereses_mes
        saldo_pendiente -= abono_capital

        if abs(saldo_pendiente) < 0.01:
            saldo_pendiente = 0.0

        fila = f"{mes:>4} | {cuota_mensual:>12,.2f} | {intereses_mes:>12,.2f} | {abono_capital:>16,.2f} | {saldo_pendiente:>15,.2f}"
        tabla.append(fila)

    return "\n".join(tabla)



ultima_tabla = None

while True:
    print("\n== Bienvenido al simulador de préstamos e intereses ==")
    print("1. Calcular tabla de amortización")
    print("2. Consultar última tabla de amortización")
    print("3. Salir")

    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 3:
                break
            else:
                print("Opción inválida. Seleccione entre 1 y 3.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número válido.")

    if opcion == 1:
        print("\nIngrese los detalles del préstamo:")
        monto, interes, tiempo = obtener_datos_prestamo()
        print(f"\nPréstamo: ${monto:,.2f} | Tasa anual: {interes * 12 * 100:.2f}% | Plazo: {tiempo} meses\n")
        ultima_tabla = calcular_tabla_amortizacion(monto, interes, tiempo)
        print(ultima_tabla)

    elif opcion == 2:
        if ultima_tabla:
            print("\nÚltima tabla de amortización calculada:\n")
            print(ultima_tabla)
        else:
            print("\nAún no se ha calculado ninguna tabla. Seleccione la opción 1 primero.")

    elif opcion == 3:
        print("Gracias por usar el simulador de préstamos e intereses. ¡Hasta luego!")
        break