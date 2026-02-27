def calcular_keytel(edad, peso, fc, genero):
    """
    Calcula el gasto calórico por minuto usando la fórmula de Keytel.
    edad: años
    peso: kg
    fc: frecuencia cardíaca (latidos por minuto)
    genero: 'h' para hombre, 'm' para mujer
    """

    if genero.lower() == 'h':
        kcal_min = (-55.0969 + 0.6309 * fc + 0.1988 * peso + 0.2017 * edad) / 4.184
    elif genero.lower() == 'm':
        kcal_min = (-20.4022 + 0.4472 * fc - 0.1263 * peso + 0.074 * edad) / 4.184
    else:
        raise ValueError("Género debe ser 'h' o 'm'")

    return kcal_min


# 🔹 Programa principal
print("=== Calculadora de Gasto Calórico (Keytel) ===")

edad = float(input("Edad: "))
peso = float(input("Peso (kg): "))
fc = float(input("Frecuencia cardíaca (ppm): "))
genero = input("Género (h = hombre, m = mujer): ")

resultado = calcular_keytel(edad, peso, fc, genero)

print(f"\nGasto estimado: {resultado:.2f} kcal por minuto")
