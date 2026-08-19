import random

print("\n========================")
print("Bienvenidos a la batalla")
print("========================")

def ascuas():
    numero= random. randint(1,100)
    if numero <= 20:
        print("\nascuas fallo")
        return 0
    elif numero <= 80:
        print("\n¡ascuas hacertó!")
        return random.randint(10,25)
    else:
        print("\n¡¡Hiciste un crtico!!")
        return random.randint (30,40)

def lanza_llamas():
    return random.randint(10,25)

def latigo_cepa():
    return random.randint(5,20)

def rayo_solar():
    numero= random. randint(1,100)
    if numero <= 30:
        print("\nrayo solar fallo")
        return 0
    elif numero <= 90:
        print("\n¡rayo solar hacertó!")
        return random.randint(15,35)

    else:
        
        print("\n¡¡Hiciste un crtico!!")
        return random.randint (35,45)

def pistola_de_agua():
    return random.randint(5,25)

def hidro_bomba():
    numero= random. randint(1,100)
    if numero <= 30:
        print("\nhidro bomba fallo")
        return 0
    elif numero <= 90:
        print("\n¡hidro bomba hacertó!")
        return random.randint(15,30)

    else:
        
        print("\n¡¡Hiciste un crtico!!")
        return random.randint (30,45)
    
def cola_de_hierro():
    return random.randint(20,35)

def impactrueno():
    numero= random. randint(1,100)
    if numero <= 35:
        print("\nimpactrueno fallo")
        return 0
    elif numero <= 85:
        print("\n¡impactrueno hacertó!")
        return random.randint(25,35)

    else:
        
        print("\n¡¡Hiciste un crtico!!")
        return random.randint (35,50)

def golpes_furia():
    numero= random.randint(1,3)
    if numero == 1:


        print("hiciste un arañazo")
        return random.randint(15,25)
    elif numero == 2:

        print("hiciste dos arañazos")
        return random.randint(15,25) *2
    else:

        print("¡¡hiciste tres arañazos!!")
        return random.randint(15,25)*3
    
def dia_de_pago():
    numero= random. randint(1,100)
    if numero <= 20:
        print("\ndia de pago fallo")
        return 0
    elif numero <= 80:
        print("\n¡dia de pago hacertó!")
        return random.randint(25,35)
    
    else:
        
        print("\n¡¡Hiciste un crtico!!")
        return random.randint (35,50)
    
def calcular_tipo(tipo_atacante,tipo_defensor,daño):
     
    if tipo_atacante == "fuego" and tipo_defensor == "planta":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)
    elif tipo_atacante == "planta" and tipo_defensor == "agua":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)
    elif tipo_atacante == "agua" and tipo_defensor == "fuego":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)
    elif tipo_atacante == "electrico" and tipo_defensor == "agua":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)
    elif tipo_atacante == "normal" and tipo_defensor == "electrico":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)
    elif tipo_atacante == "agua" and tipo_defensor == "normal":
            print("¡¡El ataque es super efectivo!!")
            daño = int(daño * 1.5)

    return daño 

pokemones= {
    "charmander":{
        "vida":100,
        "tipo":"fuego",
        "ataques":{
            "ascuas": ascuas,
            "lanza llamas":lanza_llamas
        }
    },
    "bulbasaur":{
        "vida":130,
        "tipo": "planta",
        "ataques":{
            "latigo cepa": latigo_cepa,
            "rayo solar": rayo_solar
        }
    },
    "squirtle":{
        "vida": 120,
        "tipo": "agua",
        "ataques":{
            "pistola de agua": pistola_de_agua,
            "hidro bomba": hidro_bomba
        }
    },
    "pikachu":{
        "vida": 90,
        "tipo": "electrico",
        "ataques":{
            "cola de hierro": cola_de_hierro,
            "impactrueno": impactrueno
        }
    },
    "meowth":{
        "vida":90,
        "tipo": "normal",
        "ataques":{
            "golpes furia": golpes_furia,
            "dia de pago": dia_de_pago
        }
        
    }
}


inventario_j1={
    "pocion normal":{
        "cantidad": 3,
        "eficacia": 30
    },
    "pocion super eficas":{
        "cantidad": 1,
        "eficacia": 60
    }
}

inventario_j2={
    "pocion normal":{
        "cantidad": 3,
        "eficacia": 30
    },
    "pocion super eficas":{
        "cantidad": 1,
        "eficacia": 60
    }
}

def turno(pokemon,pokemon_enemigo,vida_enemigo,jugador,inventario,vida):
     
    print("\n==========",jugador,"==========")
    
    ataques = pokemones[pokemon]["ataques"]
    pociones = inventario
    
    while True:
    
        print("\nElige un movimiento:\n-inventario\n-atacar\n")
        eleccion_1= input().lower()
        
        if eleccion_1 == "inventario" or eleccion_1 == "atacar":
            break

    if eleccion_1 == "atacar":

        while True:

            print("Elige un ataque:")

            for i in ataques:
                print("-",i)

            eleccion = input().lower()

            if eleccion in ataques:
         
                daño = ataques[eleccion]()

                tipo_atacante = pokemones[pokemon]["tipo"]
                tipo_defensor = pokemones[pokemon_enemigo]["tipo"]

                daño = calcular_tipo(tipo_atacante,tipo_defensor,daño)

                vida_enemigo -= daño
                vida_enemigo = max(0,vida_enemigo)

                print("Hiciste",daño,"de daño")

            else:
                print("ataque no valido")

            if eleccion in ataques:
                break

    elif eleccion_1 == "inventario":
        
        while True:
            print("elige una pocion:")

            for i in pociones:
                print("-", i, "(Cantidad:", pociones[i]["cantidad"], ")")
            
            eleccion_p = input().lower()
            

            if eleccion_p in pociones:

                if pociones[eleccion_p]["cantidad"] > 0:

                    curacion = pociones[eleccion_p]["eficacia"]

                    vida += curacion
                    vida = min(vida, pokemones[pokemon]["vida"])

                    pociones[eleccion_p]["cantidad"] -= 1
                    
                    print("Te curaste",curacion,"de vida")
                    
                    break

                else:
                    print ("no te quedan mas de estas pociones")

            else:
                print("pocion no valida")


    return vida_enemigo,vida

def atacar_ia(pokemon,pokemon_enemigo,vida_enemigo):
    
    ataques = pokemones[pokemon]["ataques"]
    lista_de_ataques = list(ataques)

    eleccion = random.choice(lista_de_ataques)

    daño= ataques[eleccion]()

    tipo_atacante = pokemones[pokemon]["tipo"]
    tipo_defensor = pokemones[pokemon_enemigo]["tipo"]

    daño = calcular_tipo(tipo_atacante,tipo_defensor,daño)

    vida_enemigo -= daño
    vida_enemigo = max(0,vida_enemigo)

    print("La ia uso:",eleccion)
    print ("La ia hizo",daño,"de daño")
    return vida_enemigo

def atacar_ia_dificil(pokemon,pokemon_enemigo,vida_enemigo):
    ataques = pokemones[pokemon]["ataques"]
    lista_de_ataques = list(ataques)

    vida_maxima = pokemones[pokemon_enemigo]["vida"]
    vida_maxima_amigo = pokemones[pokemon]["vida"]
    ataque_fuerte = lista_de_ataques[0]
    ataque_suave = lista_de_ataques[1]

    if vida_enemigo > vida_maxima * 0.70:
        numero= random.randint(1,100)
    
        if numero <= 70:
            eleccion = ataque_suave
        else:
            eleccion = ataque_fuerte
    else:
        if vida_enemigo < vida_maxima *0.30:
            eleccion = ataque_fuerte
        else:
            eleccion = ataque_suave

    daño= ataques[eleccion]()
    tipo_atacante = pokemones[pokemon]["tipo"]
    tipo_defensor = pokemones[pokemon_enemigo]["tipo"]
            
    daño = calcular_tipo(tipo_atacante,tipo_defensor,daño)
            
    vida_enemigo -= daño
    vida_enemigo = max(0,vida_enemigo)
            
    print("La ia uso:",eleccion)
    print ("La ia hizo",daño,"de daño")
    return vida_enemigo

def turno_ia_facil(pokemon, pokemon_enemigo, vida_enemigo, vida):

    print("\n========== turno de la ia ==========")

    atacar_ia(pokemon,pokemon_enemigo,vida_enemigo)

    return vida_enemigo,vida

def ia_media(pokemon, pokemon_enemigo, vida_enemigo, vida):

    ataques = pokemones[pokemon]["ataques"]
    lista_de_ataques = list(ataques)

    eleccion = random.choice(lista_de_ataques)
    
    lista_de_pociones = []

    for pociones in inventario_j2:
        if inventario_j2[pociones]["cantidad"] > 0:
            lista_de_pociones.append(pociones)

    vida_maxima = pokemones[pokemon]["vida"]

    if vida <= vida_maxima * 0.40:
        
        if len(lista_de_pociones) >0:
       
            eleccion_p = random.choice(lista_de_pociones)

            curacion = inventario_j2[eleccion_p]["eficacia"]

            vida += curacion
            vida= min(vida,vida_maxima)

            inventario_j2[eleccion_p]["cantidad"] -= 1
            print("La IA usó", eleccion_p)
        
        else:
           
            vida_enemigo = atacar_ia(pokemon,pokemon_enemigo,vida_enemigo)

    else:
        vida_enemigo = atacar_ia(pokemon,pokemon_enemigo,vida_enemigo)

    return vida_enemigo,vida

def ia_dificil(pokemon, pokemon_enemigo, vida_enemigo, vida):

    ataques = pokemones[pokemon]["ataques"]
    lista_de_ataques = list(ataques)

    vida_maxima = pokemones[pokemon_enemigo]["vida"]
    vida_maxima_amigo = pokemones[pokemon]["vida"]


    lista_de_pociones = []

    for pociones in inventario_j2:
        if inventario_j2[pociones]["cantidad"] > 0:
            lista_de_pociones.append(pociones)

    pocion_supereficas = "pocion super eficas"
    pocion_normal = "pocion normal"

    if vida > vida_maxima_amigo *0.40:

        vida_enemigo = atacar_ia_dificil(pokemon,pokemon_enemigo,vida_enemigo)

    else:
        if len(lista_de_pociones)>0:
            if vida > vida_maxima_amigo *0.25 and inventario_j2[pocion_normal]["cantidad"] > 0:
                eleccion_p = pocion_supereficas
            elif inventario_j2[pocion_normal]["cantidad"] > 0:
                eleccion_p = pocion_normal
            else:
                eleccion_p = random.choice(lista_de_pociones)

            curacion = inventario_j2[eleccion_p]["eficacia"]

            vida += curacion
            vida= min(vida,vida_maxima_amigo)

            inventario_j2[eleccion_p]["cantidad"] -= 1
            print("La IA usó", eleccion_p)      
        else:
            vida_enemigo = atacar_ia_dificil(pokemon,pokemon_enemigo,vida_enemigo)
    
    return vida_enemigo,vida,

while True:

    print("\n===============") 
    print(" modo de juego")
    print("===============")

    print("\n1. Dos jugadores")
    print("\n2. Contra IA")
    
    modo = input("\nseleccione un modo de juego: ").lower()
    if modo == "dos jugadores":
        break
    elif modo == "contra ia":
        break
    else:
        print("\nModo de juego no valido")

while True:

    if modo == "contra ia": 
        print("\n===============")
        print("  Dificultad")
        print("===============")
        print("facil\nmedia\ndificil")
        dificultad = input("\nque dificultad eliges?: ")
        dificultades = ["facil","media","dificil"]
        if dificultad in dificultades:
            break
        else:
            print("Dificultad no valida")

while True:

    pokemon_jugador_1 = input("\nElige tu pokemon jugador 1:\n1.bulbasaur\n2.charmander\n3.squirtle\n4.pikachu\n5.meowth\n").lower()
    
    if modo == "dos jugadore":
    
        pokemon_jugador_2 = input("\nElige tu pokemon jugador 2:\n1.bulbasaur\n2.charmander\n3.squirtle\n4.pikachu\n5.meowth\n").lower()
    elif modo == "contra ia":

        pokemon_jugador_2 = random.choice(list(pokemones))
        print("la ia eligio:",pokemon_jugador_2)
    
    if pokemon_jugador_1 in pokemones and pokemon_jugador_2 in pokemones:
        break
    
    else:
        print("Pokemon no valido")

vida_j1 = pokemones[pokemon_jugador_1]["vida"]
vida_j2 = pokemones[pokemon_jugador_2]["vida"]

def vida():
    print("\n==================================")
    print("jugador 1: HP", vida_j1,"/",pokemones[pokemon_jugador_1]["vida"])
    
    if modo == "dos jugadores":
    
        print("jugador 2: HP", vida_j2,"/",pokemones[pokemon_jugador_2]["vida"])
        print("==================================")
    elif modo == "contra ia":

        print("ia:HP", vida_j2,"/",pokemones[pokemon_jugador_2]["vida"])
        print("==================================")

print("\n===================")
print("Comiensa la batalla")
print("===================")

while vida_j1 > 0 and vida_j2 > 0 :

    vida()

    vida_j2,vida_j1 = turno(pokemon_jugador_1,pokemon_jugador_2,vida_j2,"jugador 1",inventario_j1,vida_j1)
    if vida_j2 <= 0:
        
        print("jugador 2 murio\n")
        print("================")
        print("¡Jugador 1 gana!")
        print("================")
        break

    if modo == "dos jugadores":
    
        vida_j1,vida_j2 = turno(pokemon_jugador_2,pokemon_jugador_1,vida_j1,"jugador 2",inventario_j2,vida_j2)
        if vida_j1 <= 0:
            print("jugador 1 murio\n")
            print("================")
            print("¡Jugador 2 gana!")
            print("================")
            break
    elif modo == "contra ia":
       
        if dificultad == "facil":

            vida_j1,vida_j2 = turno_ia_facil(pokemon_jugador_2,pokemon_jugador_1,vida_j1,vida_j2) 
            if vida_j1 <= 0:
                print("jugador 1 murio\n")
                print("================")
                print("¡La ia gana!")
                print("================")
                break

        elif dificultad == "media":
           
            vida_j1,vida_j2 = ia_media(pokemon_jugador_2,pokemon_jugador_1,vida_j1,vida_j2)
            if vida_j1 <= 0:
                print("jugador 1 murio\n")
                print("================")
                print("¡La ia gana!")
                print("================")
                break
        else:
            vida_j1,vida_j2 = ia_dificil(pokemon_jugador_2,pokemon_jugador_1,vida_j1,vida_j2)
            if vida_j1 <= 0:
                print("jugador 1 murio\n")
                print("================")
                print("¡La ia gana!")
                print("================")
                break