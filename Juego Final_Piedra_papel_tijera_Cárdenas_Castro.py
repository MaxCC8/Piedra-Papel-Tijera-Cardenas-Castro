# PROYECTO INTEGRADOR: PIEDRA, PAPEL O TIJERA (VERSIÓN FINAL AL 100%)
# ESTÉTICA: RETRO / PIXEL ART EN LA TERMINAL

# Aquí importo la librería random para el azar de la computadora y la bomba
import random

# Función sencilla para dejar un buen espacio entre pantallas (son 4 líneas vacías)
def dejar_espacio():
    print("")
    print("")
    print("")
    print("")

# Función para dibujar el título retro del juego con brillos de 4 puntas
def mostrar_portada():
    print("======================================================")
    print("    │         .                         *           ")
    print("  ──┼──                                              ")
    print("    │  █▀█ █ █▀▀ █▀▄ █▀█ ▄▀█   █▀█ ▄▀█ █▀█ █▀▀ █    ")
    print("       █▀▀ █ ██▄ █▄▀ █▀▄ █▀█   █▀▀ █▀█ █▀▀ ██▄ █▄▄  ")
    print("  .                                            .      ")
    print("          *        O   ▀█▀ █   █ █▀▀ █▀█ ▄▀█ - + -      ")
    print("       .                █  █ ▄█▀ ██▄ █▀▄ █▀█   '      ")
    print("======================================================")
    print("           >>> EDICIÓN FINAL RETRO :D <<<          ")
    print("======================================================")

# Función para explicar las reglas y la leyenda secreta de la Bomba
def mostrar_reglas():
    print("")
    print("==================================================")
    print("--- REGLAS DEL JUEGO ---")
    print("- ¡Hey! ¿Qué tal? Las reglas son las clásicas de toda la vida:")
    print("- La Piedra aplasta a la Tijera, la Tijera corta al Papel y el Papel envuelve a la Piedra.")
    print("- Si eliges lo mismo que la computadora, hay un empate y nadie suma puntos.")
    print("")
    print("--- UNA LEYENDA DEL JUEGO ---")
    print("- Oye, pero te cuento algo, se dice por ahí que a veces aparece la 'BOMBA' como una cuarta opción secreta...")
    print("- Aunque la verdad, nadie sabe si es real o solo es un cuento.")
    print("...")
    print("- Supuestamente la Bomba le gana a la Piedra y el Papel, pero pierde si la Tijera le corta la mecha.")
    print("- ¡Ojo! Se supone que si ganas con ella, le ROBAS 2 puntos a la computadora (y viceversa si pierdes, así que ten cuidado).")
    print("- Y dicen que si ambos sacan Bomba al mismo tiempo... ¡explota el marcador de los dos causando un daño masivo! ¡Qué loco!")
    print("")
    print("A mí no me ha salido jaja, pero ¿te atreves a buscarla o crees que son puro cuento?")
    print("==================================================")

# Función para mostrar los carteles retro de victoria, derrota, empate, explosión o alerta
def mostrar_resultado_retro(estado):
    if estado == "ganaste":
        print("  █▀▀ ▄▀█ █▄ █ ▄▀█ █▀ ▀█▀ █▀▀ █")
        print("  █▄█ █▀█ █ ▀█ █▀█ ▄█  █  ██▄ ▄")
        dejar_espacio()
    elif estado == "perdiste":
        print("  █▀█ █▀▀ █▀█ █▀▄ █ █▀ ▀█▀ █▀▀")
        print("  █▀▀ ██▄ █▀▄ █▄▀ █ ▄█  █  ██▄")
        dejar_espacio()
    elif estado == "empate":
        print("  █▀▀ █▀▄▀█ █▀█ ▄▀█ ▀█▀ █▀▀")
        print("  ██▄ █ ▀ █ █▀▀ █▀█  █  ██▄")
        dejar_espacio()
    elif estado == "explosion":
        print("        ........                                    ,,,,,,,,         ")
        print("                        r   (   ) `   へ                                ")
        print("                   イ  \"\"\"   (       ゝ  ゝ                             ")
        print("                 /  (      (        \\    ) \\                           ")
        print("                (       `  ,              ゝ  )                            ")
        print("         .......  ゞ ( .       ノ . ノ ノ ........   .....            ")
        print("       .............. > 、ゝ >....|  |...,, ノソ ..............        ")
        print("      _ _i=n_ ._ [I_ ..……,, .--;\"!  i;;;~ - 丶_ii_i=n_ [I h_          ")
        print("       /==H=ロロ-. r  ,~—\"'| !  |\"'—べ  ゞ 「!=FH=ロロ                    ")
        print("     ¶:::-开-门::(  (       ||    |       )  )=HロП=_П                     ")
        print("     П=_П「Ⅱヾ、  ⌒~\"\"\"\"\"\"\"\"⌒~'\"'  ノ;;\":::日ITП|:::.....             ")
        print("     Д日IT|,,..:\"\"\"'  \"\"\"'——┰——r——~\"\"\"'    :::日IT::::                ")
        print("     FH=n.:::::'            |    |            :::FL日|」::::             ")
        print("     ロП=::::::.           ノ   从 ゝ          .::田:/==Д::              ")
        print("     ロ=П田::::                               ::::Г | ≠ ∩::::           ")
        print("     Г | ≠ ∩ П::::.                      .  ::::Eヨ::日IT|O::::         ")
        print("     Д日IT|O_П::::::::                  ::::::::田:凵П_=H::             ")
        print("     =Hロ凵П=_Пロ=HロП:::..............:::::::::ロロロH「I.FFI            ")
        print("")
        print("          *  .  *   █▀█ █▀█ █▀█ █▀█ █▀▄▀█ █ █     *  .  *              ")
        print("          .  *  .   █▀▄ █░█ █░█ █░█ █░▀░█ █ █    .  *  .              ")
        print("         *  .  *    █▄█ █▄█ █▄█ █▄█ █░░░█ ▄ ▄    *  .  *              ")

        dejar_espacio()

    elif estado == "felicidades":
        print("  █▀▀ █▀▀ █   █ █▀▀ █ █▀▄ ▄▀█ █▀▄ █▀▀ █▀ █")
        print("  █▀  ██▄ █▄▄ █ █▄▄ █ █▄▀ █▀█ █▄▀ ██▄ ▄█ ▄")
        print("")


# --- INICIO DE LA EJECUCIÓN DEL PROGRAMA ---
mostrar_portada()

# Variables para el marcador y la racha de victorias
puntos_usuario = 0
puntos_pc = 0
racha_victorias = 0
jugando = True

# Bucle principal del menú
while jugando == True:
    print("==================================================")
    print(" MARCADOR -> Tú:", puntos_usuario, "pts | PC:", puntos_pc, "pts | Racha:", racha_victorias)
    print("==================================================")
    print(" 1. Jugar")
    print(" 2. Ver reglas y ver una leyenda secreta")
    print(" 3. Salir del juego")
    
    opcion = input("Elige una opción (1, 2 o 3): ")

    # Opción 1: Modo de juego continuo ronda tras ronda
    if opcion == "1":
        en_partida = True
        
        while en_partida == True:
            dejar_espacio()
            print("==================================================")
            print(" EN PARTIDA | Tú:", puntos_usuario, "pts | PC:", puntos_pc, "pts | Racha:", racha_victorias)
            print(" (Escribe '3' en cualquier momento para volver al menú)")
            print("==================================================")
            
            # Listas separadas para el usuario y la computadora
            opciones_usuario = ["piedra", "papel", "tijera"]
            opciones_pc = ["piedra", "papel", "tijera"]
            
            # Probabilidad de 1 en 8 de que te salga la leyenda de la Bomba a ti
            if random.randint(1, 8) == 1:
              print("")
              mostrar_resultado_retro("felicidades")
              print("Encontraste la leyenda secreta de la 'BOMBA'.")
              print("Si la escoges puedes ganar el doble o perder el doble, ¡así que elige con cuidado!")
              opciones_usuario.append("bomba")
              jugada_usuario = input("Escribe PIEDRA, PAPEL, TIJERA o BOMBA (o 3 para menú): ")

            else:
                jugada_usuario = input("Escribe PIEDRA, PAPEL o TIJERA (o 3 para menú): ")

            # Si el usuario escribe el 3, sale de las rondas y regresa al menú principal
            if jugada_usuario == "3":
                dejar_espacio()
                print("Volviendo al menú principal...")
                dejar_espacio()
                mostrar_portada()
                en_partida = False
            else:
                # Normalizo la entrada si el jugador escribió en MAYÚSCULAS
                if jugada_usuario == "PIEDRA":
                    jugada_usuario = "piedra"
                elif jugada_usuario == "PAPEL":
                    jugada_usuario = "papel"
                elif jugada_usuario == "TIJERA":
                    jugada_usuario = "tijera"
                elif jugada_usuario == "BOMBA":
                    jugada_usuario = "bomba"

                # Verifico primero que la jugada esté permitida en esta ronda
                if jugada_usuario not in opciones_usuario:
                    print("")
                    print("JUGADA NO VÁLIDA. Esa opción no está disponible en esta ronda.")
                else:
                    # Solo si la jugada es válida, la computadora elige y comparamos
                    if random.randint(1, 8) == 1:
                        opciones_pc.append("bomba")
                        
                    jugada_pc = random.choice(opciones_pc)

                    print("")
                    print("TÚ ELEGISTE:", jugada_usuario)
                    print("LA COMPUTADORA ELIGIÓ:", jugada_pc)
                    print("")

                    # Caso especial 1: ¡Empate de BOMBAS! (Explosión mutua)
                    if jugada_usuario == "bomba" and jugada_pc == "bomba":
                        mostrar_resultado_retro("explosion")
                        print("Oye, ¿estás bien? ...Tal vez tú sí, pero tu marcador y el de la computadora PERDIERON 4 PUNTOS gracias a la explosión de ambas bombas. ¡¡Qué locura!!")
                        print("Pero no te desanimes, tienes que recuperar esos puntos, ¡vamos vamoos!")
                        puntos_usuario = puntos_usuario - 4
                        if puntos_usuario < 0:
                            puntos_usuario = 0
                        puntos_pc = puntos_pc - 4
                        if puntos_pc < 0:
                            puntos_pc = 0
                        racha_victorias = 0

                    # Caso 2: Empate normal
                    elif jugada_usuario == jugada_pc:
                     mostrar_resultado_retro("empate")
                     print("¡ES UN EMPATE! Nadie suma ni pierde puntos.")


                    # Caso 3: Gana el usuario
                    elif (
                        (jugada_usuario == "piedra" and jugada_pc == "tijera") or
                        (jugada_usuario == "papel" and jugada_pc == "piedra") or
                        (jugada_usuario == "tijera" and jugada_pc == "papel") or
                        (jugada_usuario == "bomba" and (jugada_pc == "piedra" or jugada_pc == "papel")) or
                        (jugada_usuario == "tijera" and jugada_pc == "bomba")
                    ):
                        mostrar_resultado_retro("ganaste")
                        racha_victorias = racha_victorias + 1
                        if jugada_usuario == "bomba" or jugada_pc == "bomba":
                            print("¡¡BOOOM!! Le quitaste dos puntos a la computadora, ahora son tuyos, ¡qué bien!")
                            puntos_usuario = puntos_usuario + 2
                            puntos_pc = puntos_pc - 2
                            if puntos_pc < 0:
                                puntos_pc = 0
                        else:
                            print("¡GANASTE LA RONDA! Sumas +1 punto.")
                            puntos_usuario = puntos_usuario + 1

                    # Caso 4: Pierde el usuario
                    else:
                        mostrar_resultado_retro("perdiste")
                        racha_victorias = 0
                        if jugada_usuario == "bomba" or jugada_pc == "bomba":
                            print("¡Auch! Has perdido dos puntos porque la computadora te los quitó, ¡pero no te desanimes, todavía puedes ganarle!")
                            puntos_pc = puntos_pc + 2
                            puntos_usuario = puntos_usuario - 2
                            if puntos_usuario < 0:
                                puntos_usuario = 0
                        else:
                            print("PERDISTE ESTA RONDA. La computadora suma +1 punto y pierdes tu racha.")
                            puntos_pc = puntos_pc + 1


    # Opción 2: Llamo a la función que muestra las reglas
    elif opcion == "2":
        dejar_espacio()
        mostrar_reglas()
        dejar_espacio()

    # Opción 3: Confirmación de salida con resumen final
    elif opcion == "3":
        print("")
        confirmar = input("¿Seguro que quieres salir del juego? (si / no): ")
        if confirmar == "si" or confirmar == "SI" or confirmar == "Sí" or confirmar == "sí" or confirmar == "SÍ":
            dejar_espacio()
            print("==================================================")
            print("RESUMEN FINAL -> Tú:", puntos_usuario, "pts | PC:", puntos_pc, "pts")
            print("¡Gracias por jugar! :) Cerrando el juego...")
            print("==================================================")
            jugando = False
            dejar_espacio()
        else:
            dejar_espacio()
            print("Volviendo al menú principal...")
            dejar_espacio()
            mostrar_portada()

    else:
        dejar_espacio()
        print("OPCIÓN NO VÁLIDA. Por favor, elige 1, 2 o 3.")
        dejar_espacio()

