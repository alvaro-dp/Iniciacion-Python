#Escribir un archivo
with open ("python_u2t3.txt", "w") as archivo:
    archivo.write("Ejemplo de escritura.\n")
    archivo.write("Segunda linea")
    
#Leer archivo
with open("python_u2t3.txt", "r") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo:")
    print(contenido)
    