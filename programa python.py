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
    
