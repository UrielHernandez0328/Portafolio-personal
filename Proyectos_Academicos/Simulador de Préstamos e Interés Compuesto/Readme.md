# Simulador de Préstamos e Intereses

Script de consola en Python para calcular tablas de amortización en pesos mexicanos y consultar el último cálculo realizado durante la sesión.

## Características

- El programa utiliza la fórmula de amortización constante equivalente a "PAGO" de Excel: *$\text{cuota} = \frac{M \cdot i}{1 - (1 + i)^{-n}}$*.
- Acepta montos con o sin signo de pesos y comas, tasas anuales con o sin % y plazos en meses (ej. 12 o 12 meses).
- Verifica que los valores sean numéricos y mayores que cero, evitando errores por entradas inválidas.
- Muestra mes a mes (desde el mes 0 como saldo inicial) la cuota mensual, el interés generado, el abono a capital y el saldo restante, ajustando el último saldo para evitar -0.00 por redondeo.
- Consulta rápida: permite volver a ver la última tabla generada sin tener que reingresar los datos.

## Requisitos

- Python 3.15.0 y no requiere librerías externas.
