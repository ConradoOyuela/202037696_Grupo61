# Inicializacion de variables, solicitando el valor por consola
monitoreo = True
nivel = int(input("Ingrese el nivel inicial del tanque (0-100): "))
ciclos = 0  # Empezamos un contador para controlar las iteraciones del bucle

# La guía nos pide un Lazo permanente de control
while monitoreo:    
    ciclos += 1 # Incrementamos el contador en cada iteración del bucle    
    
    if ciclos > 45: # Se implementa un mecanismo de parada ('break') tras 45 ciclos.    
        print("\n--- Limite de seguridad: Se evitó bucle infinito en el muestreo. ---")
        break                
    
    # Debe ser la primera condición evaluada para detener el monitoreo inmediatamente.
    if nivel == 0 or nivel == 100:
        print(f"[{ciclos}] ERROR: Falla de lectura del sensor (Nivel critico: {nivel}%)")
        monitoreo = False        
    
    elif nivel < 15: # Para accionar el encender tenemos este mínimo
        print(f"[{ciclos}] Control: Bomba encendida - Nivel bajo. (Nivel actual: {nivel}%)")
        nivel += 5        
    
    elif nivel >= 15 and nivel <= 85: # En este estado la operación se mantiene normal
        print(f"[{ciclos}] Control: Operación hidraulica normal. (Nivel actual: {nivel}%)")
        nivel += 2            
    
    else: # Para apagar usamos else para cualquier valor superior al 85%
        print(f"[{ciclos}] Control: Bomba apagada - Tanque lleno. (Nivel actual: {nivel}%)")
        nivel -= 4
