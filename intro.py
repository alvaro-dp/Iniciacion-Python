#1. Variables
nombre_curso = '   Python   ' #asigna un espacio en la RAM
print(nombre_curso, type(nombre_curso))
CantidadAlumnos = 110
PuntajeQ1 = 9.2
estaAprobado = False

######################
#--- 2. Strings Cadenas ---
descripcion_curso = ''' 
El lemguaje que esta hasta en la sopa, aprende ciencia de datos, ML, backend, etc
Exitos... 
''' # gracias a  las triples comillas podemos escribir un string de varias lineas""""""
print(descripcion_curso)

print(len(descripcion_curso)) #len() cuenta los caracteres de la cadena
print(nombre_curso[0:8]) #[desde:hasta] [5:]

#2.1. Format Strings
proposito_curso = 'ciencia de datos'
VarConcatenada = f"{nombre_curso} para {proposito_curso}"
print(VarConcatenada)

#2.2. Metodos de String, podemos encadenar metodos miCadena.strip().capitalize()
print(nombre_curso.upper()) #convierte todo en mayuscula
print(nombre_curso.lower()) #convierte todo en minuscula
print(proposito_curso.capitalize()) #convierte la cadena en tipo oracion
print(proposito_curso.title()) #convierte las primeras letras en mayuscula
print(proposito_curso.strip()) #quita los espacios en blanco de la derecha ( rstrip() ) e hizquierda ( lstrip() )

#busqueda
print(proposito_curso.find("dat")) # buscamos una cadena en otra, nos devuelve el indice de la primera concurrencia, si no encuentra la cadena devuelve -1
print(proposito_curso.index("dat")) # Funciona de igual manera que find, pero si no encuentra el valor lanza un error

print(proposito_curso.isnumeric()) #si es numerico True o False
print(proposito_curso.isalpha()) #si es alfanumerico True o False

print(proposito_curso.count("a")) # cuenta las coincidencias, verifica cuantas veces esta la cadena
print(len(proposito_curso)) # len() es una funcion y cuenta los caracteres de una cadena

print(proposito_curso.startswith("dat")) # verifica si empieza con ese caracterer True o False
print(proposito_curso.endswith("dat")) # verifica si termina con ese caracterer True o False

print(proposito_curso.replace("dat", "metadat")) #busca y remplaza
print(proposito_curso.split(",")) #nos devuelve una matriz, una kista separado por el delimitador pasado
print("ciencia" not in descripcion_curso) #te devuelve un booleano a diferencia de find()

#################
# 3. LISTAS

mi_lista = ["alvaro", 27, True] #matriz
len(mi_lista) # Devueleve la cantidad de elmentos al igual que en los arrays: 3

con_append = mi_lista.append("nuevo elemento") # .append() Agregando elementos
con_insert = mi_lista.insert(2,"inserta y desplaza") # .insert() agrega en un indice esecifico, si hay elementos desplaza los demas valores a la derecha
con_extend = mi_lista.extend([False, 2026]) # .extend([]) agrega varios elementos a la lista
mi_lista.pop(0) # .pop(n) Eliminado por su inice, si se quiere eliminar el ultimo elemento se usa .pop(-1)
mi_lista.remove("alvaro") # remove("nombre valor") elimina por su valor, si no lo encuentra devuelve una excepcion
mi_lista.sort() # .sort() ordena false, true, menor, mayor
mi_lista.reverse() # .sort(reverse=Tue) invierte el orden
mi_lista.clear() #elimina toda la lista
mi_lista.index(True) #encontrando el indice de un elemento, buscando el elemento completo

#################
# 4. TUPLAS

mi_tupla = ("alvaro", 27, True) #a diferencia de la lista no se puede modificar
# para mostrar es con corchetes mi_tupla[2]: True

mi_conjunto = {"alvaro", 27, True}  # set, no se puede modificar pero si redefinir y no muestra duplicados cuando lo imprimes. No se puede acceder a ellos por indices solo se accede por bucles

mi_diccionario = {
    "nombre" : "Alvaro", "cargo" : "Ing", "age": 27
}
# se accede por mi_diccionario["nombre"]: Alvaro


#5. Secuencias de Escape \
escapesPy = "muestra \' \" comillas dobles o simples \n Un salto de linea \\"
print(escapesPy)

#6. numeros y funciones
imaginario = 2 +2j #j
integer = 3
integer /= 5 #0.6
print(integer)

round(105.7) # devuelve el numero entero mas cercano output:106
abs(-77) #valor absoluto output:77

# metodos principales de math
import math

math.ceil(1.1) # output:2 el mayor mas cercano
math.floor(1.999) # output:1 el menor mas cercano
math.isnan(23) #sirve si le pasamos numeros reales y pregunta si no es un numero output:False
math.pow(10,3) #exponentes
math.sqrt(9) #raiz

#7. Ejerciod de Calculadora

n1 = input("ingresa n1: ")
n2 = input("ingresa n2: ")
print(f"la suma de {n1} y {n2} es {int(n1)+int(n2)}")

#transformaciones
#str(dato) 
#float()
#bool()



