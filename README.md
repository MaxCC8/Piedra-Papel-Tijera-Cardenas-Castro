# Piedra-Papel-Tijera-Cardenas-Castro

## Sobre el proyecto y mi enfoque

En este repositorio subo el primer avance de mi juego de Piedra, Papel o Tijera hecho en Python. Lo pensé para jugarlo directamente desde la terminal de Visual Studio Code pero dándole un toque visual retro con estilo pixel art en texto. La idea es sencilla, que cualquiera pueda jugar una partida rápida contra la computadora sin depender de nadie más. Ya que este avance es solo el 50% del desarrollo, por ahora cubrí el menú principal con un bucle básico y las reglas de decisión con condicionales; y aunque todavía me falta implementar el sistema de rachas, los modos de juego y el historial, esas son cosas que tendré en cuenta para la entrega final.

## Base técnica del desarrollo

Tres cosas me ayudaron a armar esta primera versión. Lo primero que hice fue dibujar el diagrama de flujo con sus rombos de decisión para tener claro cada camino antes de tocar el código. En segundo lugar, combiné un bucle while con estructuras condicionales, operadores relacionales y operadores lógicos en Python. También importé la librería random para que la computadora pueda elegir su jugada al azar y hacer el juego funcional.

## Evolución de código y manejo de errores
Pasé del diagrama de flujo al código en Python. Para ordenar cada ronda utilicé un bucle while. Lo combiné con condicionales "if", "elif" y "else" y operadores lógicos "and" y "or". También pensé en los errores más comunes que se pueden cometer al escribir. Por eso puse avisos por si el jugador elige una opción fuera del menú. Lo mismo ocurre si comete un error al escribir su jugada, evitando así que el programa falle. También añadí una pregunta antes de salir para que no se cerrara el juego por error.

## Innovación y siguientes pasos
Con el objetivo de darle identidad propia a este clásico, diseñé una portada en arte ASCII estilo pixel art que hace a la terminal una experiencia retro. De esta forma logré unir la teoría de lógica de programación con el diseño visual que planteé desde el principio. Para la entrega final (el otro 50%) sumaré el marcador de puntos acumulado, rachas de victorias y modos de partida.

## Video explicativo y demostrativo (Avance del 50%)
https://mailinternacionaledu-my.sharepoint.com/:v:/g/personal/rocardenasca_uide_edu_ec/IQDsm6BamVruQ7VwzjDJcL-kAeyb5Uaj8gaehPYS8G8XLn8?e=8gfkfc&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D

## Proyecto Integrador: Piedra, Papel o Tijera (Edición Retro)

* **Nombre del proyecto:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas (Piedra, Papel o Tijera en Python)
* **Integrante:** Roberto Maximiliano Cárdenas Castro
* **Fecha:** 13 de diciembre de 2026

## Objetivo del sistema
Desarrollar una aplicación interactiva en terminal con estética retro que funcione como una pausa activa rápida y accesible durante jornadas de estudio o trabajo, aplicando estructuras de datos, condicionales, bucles y funciones en Python.

## Descripción de funcionalidades (Versión Final 100%)
* **Estética retro en terminal:** Portada con brillos de 4 puntas en arte ASCII y carteles visuales para victoria, derrota, empate y explosión.
* **Modo de juego continuo:** Bucle principal y bucle de partida que permiten jugar ronda tras ronda sin cerrar el programa, con opción de volver al menú presionando `3`.
* **Marcador y racha en tiempo real:** Conteo dinámico de puntos del jugador, puntos de la computadora y racha de victorias consecutivas.
* **Leyenda secreta de la "Bomba":** Probabilidad aleatoria de 1 en 8 de desbloquear una cuarta jugada especial que roba 2 puntos al rival o provoca una explosión mutua en arte ASCII (-4 puntos para ambos) en caso de empate de bombas.
* **Validación de errores:** Filtros que aceptan jugadas en mayúsculas o minúsculas y bloquean opciones no permitidas.

## Impacto tecnológico en la sociedad
Pasar muchas horas frente a pantallas genera fatiga mental. Este software demuestra cómo una herramienta ligera y nostálgica puede servir como pausa activa saludable, permitiendo despejar la mente en pocos minutos sin depender de internet ni de otros jugadores.

## Video demostrativo final
[Ver video demostrativo del juego completo](PEGA_AQUI_EL_LINK_DE_TU_VIDEO_FINAL)
