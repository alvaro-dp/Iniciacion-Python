# LISTA: Las listas son colecciones ordenadas y mutables. Permiten duplicados

frutas = ['manzana','pera','uva'] # Definicion de una lista

frutas[1] # output: "pera" Accediendo a elementos

frutas[1] = 'durazno' # Modificar elementos

frutas.append("uva") # Agregar elementos

frutas.remove("manzana") # Eliminar Elementos

for fruta in frutas:
    print(fruta) #Recorrer Lista
    
    
#Lista de diccionarios con informacion de Empleados
empleados = [
    {"nombre": "Luis", "edad": 30, "salario": 2500},
    {"nombre": "Madeleine", "edad": 25, "salario": 3200},
    {"nombre": "Carlos", "edad": 40, "salario": 4500}
]

#Filtrar empleados con salario mayor a 300 usando List Comprehedion
empleados_altos_salarios = [e for e in empleados if e["salario"] > 3000]
# Ordenar empleados por edad (de menor a mayor)
empleados_ordenados = sorted(empleados, key = lambda e: e["edad"])
# Obtener solo los nombres de los empleados
solo_nombres = [e["nombre"] for e in empleados]


#TUPLA : Colecciones ordenadas inmutables, permiten duplicados
colores = ("rojo", "verde", "azul", "rojo") #definicion
colores[1] # Acceso
# colores[1] = "amarillo"  # TypeError: 'tuple' object does not support item assignment
for color in colores:
    print(color) # Recorrer de tuplas

# Desempaquetado de tuplas
rojo, verde, azul, _rojo = colores
print(rojo, verde, azul)  # rojo verde azul

# Diccionario con coordenadas (x,y) 
ubicaciones = {
    (10,20) : "Punto A",
    (10,20) : "Punto A",
    (10,20) : "Punto A"
 }

ubicaciones[(10,20)] # Acceder al valor, Punto A

for coord, lugar in ubicaciones.items():
    print(f"coordenadas {coord} -> {lugar}")


#CONJUNTOS: Coleciones no ordenadas y sin elemnetos duplicados.
# Definiendo un conjunto
numeros = {1, 2, 3, 4, 2, 3}
print(numeros)  # {1, 2, 3, 4} (Elimina duplicados automáticamente)

# Agregar elementos
numeros.add(5)
print(numeros)  # {1, 2, 3, 4, 5}

# Eliminar elementos
numeros.remove(3)
print(numeros)  # {1, 2, 4, 5}

# Verificar si un elemento existe
print(2 in numeros)  # True

# Recorrer conjunto
for num in numeros:
    print(num)

# Definiendo dos conjuntos
grupo_a = {"Luis", "Madeleine", "Carlos", "Michelle"}
grupo_b = {"Carlos", "Michelle", "Elena", "Pedro"}

# Unión de conjuntos (todos los elementos únicos)
union = grupo_a | grupo_b
print(union)  # {'Luis', 'Madeleine', 'Carlos', 'Michelle', 'Elena', 'Pedro'}

# Intersección (elementos comunes)
interseccion = grupo_a & grupo_b
print(interseccion)  # {'Carlos', 'Michelle'}

# Diferencia (elementos en A pero no en B)
diferencia = grupo_a - grupo_b
print(diferencia)  # {'Luis', 'Madeleine'}

# Diferencia simétrica (elementos que están en uno u otro, pero no en ambos)
diferencia_simetrica = grupo_a ^ grupo_b
print(diferencia_simetrica)  # {'Luis', 'Madeleine', 'Elena', 'Pedro'}

# Los diccionarios son colecciones desordenadas de pares clave-valor. Permiten acceder a valores mediante una clave en lugar de un índice.
# 
# Definiendo un diccionario
persona = {
    "nombre": "Juan",
    "edad": 25,
    "ciudad": "Quito"
}

print(persona)  # {'nombre': 'Juan', 'edad': 25, 'ciudad': 'Quito'}

# Acceder a valores
print(persona["nombre"])  # Juan

# Modificar valores
persona["edad"] = 30
print(persona)  # {'nombre': 'Juan', 'edad': 30, 'ciudad': 'Quito'}

# Agregar un nuevo par clave-valor
persona["profesion"] = "Doctor"
print(persona)  # {'nombre': 'Juan', 'edad': 30, 'ciudad': 'Quito', 'profesion': 'Ingeniero'}

# Eliminar una clave
del persona["ciudad"]
print(persona)  # {'nombre': 'Juan', 'edad': 30, 'profesion': 'Ingeniero'}

# Recorrer un diccionario
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
    
    # Diccionario con información de estudiantes y sus calificaciones por materia
estudiantes = {
    "Juan": {"Matemáticas": 90, "Historia": 80, "Ciencias": 85},
    "Ana": {"Matemáticas": 95, "Historia": 75, "Ciencias": 90},
    "Carlos": {"Matemáticas": 70, "Historia": 85, "Ciencias": 80}
}

# Acceder a la calificación de una materia específica
print(estudiantes["Ana"]["Historia"])  # 75

# Promedio de notas por estudiante
for estudiante, materias in estudiantes.items():
    promedio = sum(materias.values()) / len(materias)
    print(f"{estudiante} tiene un promedio de {promedio:.2f}")

# Contar la cantidad de estudiantes con calificaciones mayores a 80 en Matemáticas
contador = sum(1 for e in estudiantes.values() if e["Matemáticas"] > 80)
print(f"Cantidad de estudiantes con más de 80 en Matemáticas: {contador}")