Nombre1= input("Como se llama el jugador 1")
Nombre2= input("Como se llama el jugador 2")

Jugador1= input("Hola jugador1! Que eliges? Piedra, papel o tijeras: " )
Jugador2= input("Hola jugador2! Que eliges? Piedra, papel o tijeras: " )

condicion1 = Jugador1 == "piedra" and Jugador2 == "tijeras"
condicion2 = Jugador1 == "papel" and Jugador2 == "piedra"
condicion3 = Jugador1 == "tijeras" and Jugador2 == "papel"

if Jugador1 == Jugador2:
    print("Ha sido un empate")
elif condicion1 or condicion2 or condicion3:
    print("ha ganado:", Nombre1)
else:
    print("Ha ganado:", Nombre2)