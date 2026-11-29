# Datos ficticios de expresion
datos = [
    ("BRCA1", 120),
    ("TP53", 45),
    ("EGFR", 300),
    ("MYC", 180),
    ("GAPDH", 20)
]


def analizar_expresion(datos):
    # Inicializamos los contadores
    baja = 0
    moderada = 0
    alta = 0

    print("CLASIFICACION DE EXPRESION GENICA")
    print("---------------------------------")

    for gen, expresion in datos:

        if expresion < 50:
            categoria = "Baja"
            baja += 1

        elif expresion <= 150:
            categoria = "Moderada"
            moderada += 1

        else:
            categoria = "Alta"
            alta += 1

        print(gen, "-", expresion, "-", categoria)

    # Mostramos el resumen
    print("\nRESUMEN DE EXPRESION GENICA")
    print("---------------------------")
    print("Genes con expresion baja:", baja)
    print("Genes con expresion moderada:", moderada)
    print("Genes con expresion alta:", alta)
    print("Total de genes analizados:", len(datos))


# Ejecutamos la funcion
analizar_expresion(datos)