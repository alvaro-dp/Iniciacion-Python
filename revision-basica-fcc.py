#1. Tipos de Datos

mi_Entero = 29   # int Integer
mi_decimal = 3.14   # Float
mi_Imaginario = 29 + 2j   # Complex
mi_cadena = 'Hola'   # String
mi_bool= False   # Booleano

mi_lista = ["alvaro", 27, True] #matriz
mi_tupla = ("alvaro", 27, True) #a diferencia de la lista no se puede modificar
# para mostrar es con corchetes mi_tupla[2]: True

mi_conjunto = {"alvaro", 27, True}  # set, no se puede modificar pero si redefinir y no muestra duplicados cuando lo imprimes. No se puede acceder a ellos por indices solo se accede por bucles

mi_diccionario = {
    "nombre" : "Alvaro", "cargo" : "Ing", "age": 27
}
# se accede por mi_diccionario["nombre"]: Alvaro


#2. Condicionales

evaluarSalario = 3500
educacion = 'Universitario'

if evaluarSalario < 5000:
    if educacion == "Maestria":
        print('Es mas que un Sr') #Condicionales anidados
    else: 
        print("Es un Sr")
elif evaluarSalario > 1200:
    print('Es un mid level')
elif evaluarSalario > 600:
    print('Es un Jr')
else:
    print('Es poco para un Jr...')
 
 
#3. Bucle (for, while)

contador = 1

while contador <= 5:
    print("Numero:", contador)
    contador += 1
    
for i in range(1, 6): print("NúmeroFor:", i) #uso de for

for dato in mi_lista :
    print("perfil: ", dato ) # Recorrer una lista con for
    
#break y continue

for numero in range(1, 6):
    if numero == 3:
        break #termina el bucle cuando llega a 3
    print(numero)
     
print("...")

for numero in range(1, 6):
    if numero == 3:
        break #salta la iteracion cuando llega a 3  output: 1 2 4 5
    print(numero)