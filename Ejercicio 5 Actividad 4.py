class LeerArchivo:
    """Lee un archivo de texto y muestra su contenido en pantalla."""

    def __init__(self, nombre_archivo):
        self.__nombre_archivo = nombre_archivo

    def leer(self):
        """Lee el archivo línea por línea y lo muestra en pantalla."""
        try:
            with open(self.__nombre_archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    print(linea, end="")
        except IOError:
            print("No se pudo leer el archivo.")

def main():
    lector = LeerArchivo(r"C:\Users\UsuarioPro\Desktop\notas.txt") #Aqui hay que definir la ubicacion del archivo txt
    lector.leer()

if __name__ == "__main__":
    main()