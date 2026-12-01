# PROYECTO: PIEDRA, PAPEL O TIJERA (AVANCE DEL 50%)
# ESTÉTICA: RETRO / PIXEL ART EN LA TERMINAL

# Aquí importo la librería random para que la computadora elija una jugada al azar
import random

# Dibujo el título retro del juego en la terminal
print("==================================================")
print("  █▀█ █ █▀▀ █▀▄ █▀█ ▄▀█   █▀█ ▄▀█ █▀█ █▀▀ █       ")
print("  █▀▀ █ ██▄ █▄▀ █▀▄ █▀█   █▀▀ █▀█ █▀▀ ██▄ █▄▄     ")
print("                                                  ")
print("              O   ▀█▀ █   █ █▀▀ █▀█ ▄▀█           ")
print("                   █  █ ▄█▀ ██▄ █▀▄ █▀█           ")
print("==================================================")
print("            >>> EDICIÓN RETRO :D <<<              ")
print("==================================================")

# Esta es una variable de control para mantener el juego encendido hasta confirmar la salida
jugando = True

# Uso este bucle while para que el menú se repita mientras la variable "jugando" sea verdadera
while jugando == True:
    print("")
    print("--- MENÚ PRINCIPAL ---")
    print(" 1. Jugar una ronda")
    print(" 2. Ver reglas del juego")
    print(" 3. Salir")
    
    # Le pido al usuario que escriba el número de la opción que quiere elegir
    opcion = input("Elige una opción (1, 2 o 3): ")

    # Si el usuario elige la opción 1, empezamos una ronda del juego
    if opcion == "1":
        print("")
        print("--- A JUGAR ---")
        jugada_usuario = input("Escribe piedra, papel o tijera: ")
        
        # La computadora elige al azar un número entre 1 y 3
        numero_azar = random.randint(1, 3)
        
        # Convierto ese número al azar en texto para la jugada de la computadora
        if numero_azar == 1:
            jugada_pc = "piedra"
        elif numero_azar == 2:
            jugada_pc = "papel"
        else:
            jugada_pc = "tijera"
            
        print("Tú elegiste:", jugada_usuario)
        print("La computadora eligió:", jugada_pc)
        print("")
        
        # Se comparan las dos jugadas usando condicionales y operadores lógicos para saber quién gana
        if jugada_usuario == jugada_pc:
            print("¡Es un EMPATE!")
        elif (jugada_usuario == "piedra" and jugada_pc == "tijera") or (jugada_usuario == "papel" and jugada_pc == "piedra") or (jugada_usuario == "tijera" and jugada_pc == "papel"):
            print("¡GANASTE la ronda!")
        elif jugada_usuario == "piedra" or jugada_usuario == "papel" or jugada_usuario == "tijera":
            print("PERDISTE esta ronda contra la computadora.")
        else:
            print("Jugada no válida. Escribe piedra, papel o tijera en minúsculas, por favor.")

    # Si el usuario elige la opción 2, muestro las reglas básicas
    elif opcion == "2":
        print("")
        print("--- REGLAS DEL JUEGO ---")
        print("- Piedra vence a Tijera | Tijera vence a Papel | Papel vence a Piedra.")
        print("- Si ambos eligen lo mismo, hay un empate.")
        print("- Nota: El marcador de rachas y modos de juego irán en la entrega final :)")

    # Si el usuario elige la opción 3, pido confirmación antes de salir
    elif opcion == "3":
        print("")
        confirmar = input("¿Seguro que quieres salir del juego? (si / no): ")
        if confirmar == "si" or confirmar == "SI" or confirmar == "Sí" or confirmar == "sí" or confirmar == "SÍ":
            print("¡Gracias por jugar! Cerrando el sistema...")
            jugando = False
        else:
            print("Volviendo al menú principal...")

    # Si escribe otra cosa en el menú, aviso del error
    else:
        print("Opción no válida. Por favor, elige 1, 2 o 3.")
