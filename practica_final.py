
def convert_currency():
    # Paso 1: Definir tasas de cambio
    exchange_rate_eur_mx = 23.70 
    exchange_rate_usd_mx = 20.70

    # Paso 2: Solicitar moneda de origen
    origen_moneda = input("Ingrese la moneda de origen para la conversión (EUR/USD): ").strip().upper()

    # Validar moneda antes de solicitar el monto
    if origen_moneda not in ("EUR", "USD"):
        print("No está disponible esta moneda")
        return

    # Paso 3: Solicitar monto a convertir
    try:
        monto_convertir = float(input("Ingrese el monto a convertir: "))
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return # Salir de la función si el monto no es válido

    # Paso 4 y 5: Realizar conversión y mostrar resultado
    if origen_moneda == "EUR":
        resultado = monto_convertir * exchange_rate_eur_mx
        print(f"El resultado de la conversión de EUR a MXN es: {resultado:.2f} MXN")
    elif origen_moneda == "USD":
        resultado = monto_convertir * exchange_rate_usd_mx
        print(f"El resultado de la conversión de USD a MXN es: {resultado:.2f} MXN")
    else:
        print("No está disponible esta moneda")

convert_currency()