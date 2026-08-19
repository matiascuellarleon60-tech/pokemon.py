nombre= ""
apellido= ""
seguro= ""

while True:
    nombre= input("¿ cual es tu nombre ? ")
    apellido= input("¿ cual es tu a pellido ? ")
    if nombre !="" and apellido !="":
        break

seguro= input("¿ seguro/a de que ese es tu nombre y apellido ?(SI O NO): ").lower()

if seguro == "si":
    print("hola", nombre, apellido)

elif seguro == "no":

    while True:
        
       nombre= input("entonces ¿cual es tu nombre? ")
       apellido= input("¿y tu appellido? ")
       if nombre !="" and apellido != "":
           break
       print("hola", nombre, apellido)

print("que bonito nombre tienes ")

if len (nombre)+ len(apellido) >= 10 :
    print( "tu nombre es un poco largo " )
    print("y esta bien")

else:
    print("tu nombre es un poco corto ")
    print("y esta bien")
