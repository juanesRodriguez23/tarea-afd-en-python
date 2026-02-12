import sys

# -----------------------------
# DEFINICIÓN DEL AFD (EDITAR)
# -----------------------------

# Estados
estados = {"q0", "q1", "q2"}

# Estado inicial
estado_inicial = "q0"

# Estados de aceptación
estados_finales = {"q2"}

# Transiciones: (estado, símbolo) → nuevo_estado
transiciones = {
    ("q0", "0"): "q0",
    ("q0", "1"): "q1",

    ("q1", "0"): "q2",
    ("q1", "1"): "q1",

    ("q2", "0"): "q2",
    ("q2", "1"): "q2",
}


# -----------------------------
# FUNCIÓN PARA SIMULAR EL AFD
# -----------------------------
def simular_afd(cadena):
    estado_actual = estado_inicial

    for simbolo in cadena:
        if (estado_actual, simbolo) in transiciones:
            estado_actual = transiciones[(estado_actual, simbolo)]
        else:
            return False  # No existe transición → Rechaza

    return estado_actual in estados_finales


# -----------------------------
# PROGRAMA PRINCIPAL
# -----------------------------
def main():
    # Validar parámetro
    if len(sys.argv) != 2:
        sys.exit()

    archivo = sys.argv[1]

    # Leer archivo
    with open(archivo, "r") as f:
        lineas = f.readlines()

    # Procesar cada cadena
    for linea in lineas:
        cadena = linea.strip()

        if simular_afd(cadena):
            print("ACEPTA")
        else:
            print("NO ACEPTA")


# Ejecutar
if __name__ == "__main__":
    main()
