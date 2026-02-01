import random

def juego_piedra_papel_tijera():
    opciones = ["piedra", "papel", "tijera"]
    puntos_jugador = 0
    puntos_computadora = 0
    
    print("=" * 40)
    print("BIENVENIDO AL JUEGO PIEDRA, PAPEL O TIJERA")
    print("=" * 40)
    
    while True:
        print("\nOpciones: piedra, papel, tijera")
        print("(Escribe 'salir' para terminar)")
        
        jugador = input("\nTu elección: ").lower().strip()
        
        if jugador == "salir":
            break
        
        if jugador not in opciones:
            print("❌ Opción no válida. Intenta de nuevo.")
            continue
        
        computadora = random.choice(opciones)
        
        print(f"\nTú elegiste: {jugador}")
        print(f"Computadora eligió: {computadora}")
        
        # Determinar ganador
        if jugador == computadora:
            print("🤝 ¡Empate!")
        elif (jugador == "piedra" and computadora == "tijera") or \
             (jugador == "papel" and computadora == "piedra") or \
             (jugador == "tijera" and computadora == "papel"):
            print("🎉 ¡Ganaste esta ronda!")
            puntos_jugador += 1
        else:
            print("😔 Perdiste esta ronda.")
            puntos_computadora += 1
        
        print(f"\nPuntuación - Tú: {puntos_jugador} | Computadora: {puntos_computadora}")
    
    # Resultado final
    print("\n" + "=" * 40)
    print("JUEGO TERMINADO")
    print(f"Puntuación final - Tú: {puntos_jugador} | Computadora: {puntos_computadora}")
    if puntos_jugador > puntos_computadora:
        print("🏆 ¡Ganaste el juego!")
    elif puntos_computadora > puntos_jugador:
        print("💻 La computadora ganó.")
    else:
        print("🤝 ¡Fue un empate!")
    print("=" * 40)

# Ejecutar el juego
if __name__ == "__main__":
    juego_piedra_papel_tijera()

