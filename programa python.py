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
                # 1. CAPTURA Y VALIDACIÓN DEL ID
        id_cliente = -1
        while id_cliente < 0:
            try:
                id_cliente = int(input("   Ingrese el ID del cliente: "))
                if id_cliente < 0:
                    print("      Error: El ID debe ser un número positivo.")
                    id_cliente = -1
            except ValueError:
                print("      Error: Ingrese un número entero para el ID.")
                id_cliente = -1

        # 2. CAPTURA Y VALIDACIÓN DE LA DURACIÓN
        duracion = -1
        while duracion < 0:
            try:
                duracion = int(input("   Ingrese la Duración (en segundos): "))
                if duracion < 0:
                    print("      Error: La duración no puede ser un número negativo.")
            except ValueError:
                print("      Error: Ingrese un número entero para los segundos.")
                duracion = -1
        # 3. CAPTURA Y VALIDACIÓN DE LOS CLICS
        clics = -1
        while clics < 0:
            try:
                clics = int(input("   Ingrese la cantidad de Clics: "))
                if clics < 0:
                    print("      Error: Los clics no pueden ser un número negativo.")
            except ValueError:
                print("      Error: Ingrese un número entero para los clics.")
                clics = -1
        
        # Guardamos la fila completa en nuestra matriz general
        matriz_clientes.append([id_cliente, duracion, clics])

    # R5: Generación del informe final con alineación de columnas
    print("\n====================================================")
    print("      INFORME FINAL DE COMPROMISO DE CLIENTES")
    print("====================================================")
    print(f"{'ID CLIENTE':<15}{'DURACIÓN':<12}{'CLICS':<10}{'COMPROMISO':<12}")
    print("----------------------------------------------------")
# Recorremos la matriz para enviar los datos a la función y mostrar el reporte
    for f in range(len(matriz_clientes)):
        id_reg = matriz_clientes[f][0]
        duracion_reg = matriz_clientes[f][1]
        clics_reg = matriz_clientes[f][2]
        
        # Llamado al módulo de cálculo
        resultado = calcular_compromiso(duracion_reg, clics_reg)
        # Impresión organizada
        print(f"{id_reg:<15}{str(duracion_reg) + 's':<12}{clics_reg:<10}{resultado:<12}")
        
    print("----------------------------------------------------")
    print("Reporte finalizado. Todos los datos fueron procesados.")

# Arrancar la ejecución de la función principal
if __name__ == "__main__":
    main()




