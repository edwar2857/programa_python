# =================================================================
# ESTUDIANTE: Jhon Edwar Fuentes Ravelo
# CURSO: Fundamentos de Programación - Código: 213022
# FASE 5: Evaluación Final POA - Banco de Problemas
# PROBLEMA 1: Evaluación del nivel de compromiso de clientes
# =================================================================

# Módulo o función para calcular la clasificación (R2, R3, R4)
def calcular_compromiso(tiempo_segundos, numero_clics):
    # Lógica estipulada en la guía
    if tiempo_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif tiempo_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Función principal que controla la lectura e interacción
def main():
    print("====================================================")
    print("      SISTEMA DE CONTROL DE CLIENTES - UNAD")
    print("====================================================")
        # R1: Validar cuántos registros se procesarán (Mínimo 5 por guía)
    cantidad_sesiones = 0
    while cantidad_sesiones < 5:
        try:
            # Aquí le indicamos al input un texto claro para que frene la consola
            cantidad_sesiones = int(input("¿Cuántas sesiones va a registrar hoy? (Mínimo 5): "))
            if cantidad_sesiones < 5:
                print("Error: La guía del curso exige registrar mínimo 5 sesiones.\n")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.\n")
                # Matriz para guardar las filas de datos
    matriz_clientes = []
    
    print("\n----------------------------------------------------")
    print("      INGRESO DE DATOS OBLIGATORIOS POR TERMINAL")
    print("----------------------------------------------------")
    
    # Ciclo para capturar la información de cada una de las sesiones
    for i in range(cantidad_sesiones):
        print(f"\n[+] Registrando datos del Cliente {i + 1} de {cantidad_sesiones}:")
        



