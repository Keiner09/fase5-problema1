# ============================================================
# Fase 5 - Evaluación Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes
# Curso: Fundamentos de Programación - UNAD
# ============================================================

# --- Datos iniciales: matriz de sesiones ---
# Formato por fila: [ID del Cliente, Duración (seg), Número de clics]
sesiones = [
    [101, 250, 12],   # Alto  (dur > 180 y clics > 8)
    [102, 45, 10],    # Bajo  (dur < 60, aunque tenga clics)
    [103, 120, 2],    # Bajo  (clics < 3)
    [104, 200, 5],    # Medio (dur > 180 pero clics no > 8)
    [105, 90, 6],     # Medio (no cumple Alto ni Bajo)
    [106, 300, 15],   # Alto
]


# --- Función: clasifica el compromiso de una sesión ---
def clasificar_compromiso(duracion, clics):
    """
    Recibe la duración (seg) y el número de clics de una sesión.
    Devuelve una cadena: 'Alto', 'Bajo' o 'Medio'.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# --- Función: genera el informe recorriendo la matriz ---
def generar_informe(matriz):
    """
    Recorre la matriz de sesiones y muestra el ID del cliente
    junto con su clasificación de compromiso.
    """
    print("=" * 45)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<12}{'Clasificación':<15}")
    print("-" * 45)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{clasificacion:<15}")

    print("=" * 45)


# --- Programa principal ---
if __name__ == "__main__":
    generar_informe(sesiones)