usuario1 = input ("BIENVENIDO JUGADOR1, ESCRIBA SU NOMBRE, ")
usuario2 = input ("BIENVENIDO JUGADOR2, ESCRIBA SU NOMBRE, ")

marcador_jugador1 = 0
marcador_jugador2 = 0

while marcador_jugador1 < 5 and marcador_jugador2 <5:
    jugador1 = input (usuario1  + " ELIJA ENTRE PIEDRA,PAPEL Y TIJERA, ").lower()
    jugador2 = input (usuario2  + " ELIJA ENTRE PIEDRA, PAPEL Y TIJERA, ").lower()

    condicion1 = jugador1 == "tijera" and jugador2 == "papel"
    condicion2 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion3 = jugador1 == "papel" and jugador2 == "piedra"

    if jugador1 == jugador2 :
        print  ( "ES UN EMPATE")
    elif condicion1 or condicion2 or condicion3:
        print (usuario1, "GANA EL PUNTO")
        marcador_jugador1 +=1
    else :
        print (usuario2, "GANA EL PUNTO")
        marcador_jugador2 +=1

if marcador_jugador1 >=5:
    print ("FELICITACIONES", usuario1, "GANASTE LA PARTIDA")
elif marcador_jugador2 >=5:
    print("FELICITACIONES", usuario2, "GANASTE LA PARTIDA")
    


    



