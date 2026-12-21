animal = "peRRito feliz"
print(animal.upper())       #esto hace que se haga todo en mayuscula 
print(animal.lower())       # esto hace que todo se haga en minuscula 
print(animal.capitalize())  #esto toma el primer caracter del string y lo hace mayuscula 
print(animal.title())       #toma la primera letra de cada palabra y las hace mayusculas
print(animal.strip())       #remueve espacios en blanco a la izquiera y a la derecha 
#puedo encadenar varios de estos metodos, es decir usar varios de estos al tiempo en la misma secuencia
## por ejemplo print(animal.strip().capitalize())          
print(animal.find("RR"))    #sirve para encontrar el indice en un string, si devuelve el valor(-1)
                            #significa que no lo encontre
print(animal.replace("RR","Gr")) #si no encuentra la cadena de caracteres no cambia nada
                                 #el primero es la cadena de caracteres que se busca y luego el valor a remplazar 
print("nch" in(animal))     # (in) me va a devolover un bolean diciendome si se encuentra o no dentro del string 
print("peRR" not in (animal)) #este busca si la cadena no se encuentra dentro del string, tambien responde con boolean (si o no)
