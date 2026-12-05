# ==============================================================================
# Curso: Fundamentos de Programación (Código: 213022) - Fase 5 Evaluación Final POA
# Estudiante: Daniel David Alfaro Martinez | Grupo: 87
# Problema N.º 1: Evaluación del nivel de compromiso de sesiones de clientes
# ==============================================================================

def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Evalúa el nivel de compromiso de una sesión individual.

    Parámetros:
        duracion (int): Tiempo de permanencia de la sesión en segundos.
        clics (int): Cantidad de interacciones (clics) realizadas en la sesión.

    Retorna:
        str: 'Alto', 'Bajo' o 'Medio' según las reglas de negocio:
             - 'Alto': duracion > 180 segundos Y clics > 8.
             - 'Bajo': duracion < 60 segundos O clics < 3.
             - 'Medio': En cualquier otro caso.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def evaluar_sesiones(matriz_sesiones: list) -> list:
    """
    Procesa la matriz completa de sesiones y construye el informe de resultados.

    Parámetros:
        matriz_sesiones (list): Lista bidimensional con filas de formato
                                [ID_Cliente, Duracion_segundos, Numero_clics].

    Retorna:
        list: Lista de tuplas con el formato (ID_Cliente, Clasificacion).
    """
    informe = []
    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        informe.append((id_cliente, nivel))
    return informe


def imprimir_informe(informe: list) -> None:
    """Despliega en consola el reporte formateado de compromiso por cliente."""
    print("=" * 48)
    print(f"{'ID DEL CLIENTE':<20} | {'CLASIFICACIÓN DE COMPROMISO':<25}")
    print("=" * 48)
    for id_cliente, clasificacion in informe:
        print(f"{id_cliente:<20} | {clasificacion:<25}")
    print("=" * 48)


def ejecutar_pruebas_unitarias() -> None:
    """Valida casos nominales, valores frontera y precedencia lógica."""
    assert clasificar_compromiso(240, 12) == "Alto", "Fallo en caso nominal Alto"
    assert clasificar_compromiso(45, 5) == "Bajo", "Fallo en duración < 60"
    assert clasificar_compromiso(150, 2) == "Bajo", "Fallo en clics < 3"
    assert clasificar_compromiso(180, 9) == "Medio", "Fallo en frontera duración = 180"
    assert clasificar_compromiso(195, 8) == "Medio", "Fallo en frontera clics = 8"
    assert clasificar_compromiso(60, 3) == "Medio", "Fallo en frontera mínima (60, 3)"
    assert clasificar_compromiso(250, 1) == "Bajo", "Fallo en precedencia: duración alta pero clics < 3"
    print("[OK] Todas las pruebas unitarias de lógica de negocio pasaron exitosamente.\n")


if __name__ == "__main__":
    # 1. Ejecución de suite de verificación
    ejecutar_pruebas_unitarias()

    # 2. Definición de matriz de datos (7 sesiones: supera el mínimo de 5 requeridas)
    # Formato por fila: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
    matriz_sesiones_clientes = [
        ["CLI-101", 240, 12],  # Alto  -> Duración > 180 y Clics > 8
        ["CLI-102", 45, 5],    # Bajo  -> Duración < 60
        ["CLI-103", 150, 2],   # Bajo  -> Clics < 3
        ["CLI-104", 180, 9],   # Medio -> Frontera exacta en duración (no supera 180)
        ["CLI-105", 195, 8],   # Medio -> Frontera exacta en clics (no supera 8)
        ["CLI-106", 60, 3],    # Medio -> Frontera inferior exacta (60s y 3 clics)
        ["CLI-107", 310, 15]   # Alto  -> Duración > 180 y Clics > 8
    ]

    # 3. Procesamiento y salida de resultados
    resultados_compromiso = evaluar_sesiones(matriz_sesiones_clientes)
    imprimir_informe(resultados_compromiso)
