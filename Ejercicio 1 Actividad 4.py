def main():

    try:
        print("Ingresando al primer try")
 
        dividendo = float(input("Ingrese el dividendo: "))
        divisor   = float(input("Ingrese el divisor: "))
 
        cociente = dividendo / divisor
        print(f"El cociente es: {cociente}")
 
    except ZeroDivisionError:
        print("División por cero")
 
    finally:
        print("Ingresando al primer finally")

    try:
        print("Ingresando al segundo try")
 
        texto = input("Ingrese un texto: ")
        posicion = int(input("Ingrese una posición a consultar: "))
 
        caracter = texto[posicion]
        print(f"El carácter en la posición {posicion} es: {caracter}")
 
    except ZeroDivisionError:
        print("División por cero")
 
    except Exception:
        print("Ocurrió una excepción")
 
    finally:
        print("Ingresando al segundo finally")
 

main()