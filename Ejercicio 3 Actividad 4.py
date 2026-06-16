class CalculoInvalidoError(Exception):
    """Excepción base para errores de cálculo numérico."""
    def __init__(self, mensaje, valor=None):
        super().__init__(mensaje)
        self.valor = valor


class ValorNegativoError(CalculoInvalidoError):
    """Se lanza cuando el valor es negativo."""
    def __init__(self, valor):
        super().__init__(
            f"El valor {valor} debe ser un número positivo", valor
        )


class TipoInvalidoError(CalculoInvalidoError):
    """Se lanza cuando el valor no es numérico."""
    def __init__(self, valor):
        super().__init__(
            f"'{valor}' no es un valor numérico válido", valor
        )

import math

class CalculosNumericos:
    """
    Clase que realiza cálculos matemáticos con manejo
    de excepciones personalizadas orientado a objetos.
    """

    def calcular_logaritmo(self, valor):
        """Calcula el logaritmo neperiano de un valor."""
        try:
            if not isinstance(valor, (int, float)):
                raise TipoInvalidoError(valor)
            if valor < 0:
                raise ValorNegativoError(valor)
            resultado = math.log(valor)
            print(f"Logaritmo de {valor} = {resultado:.4f}")
            return resultado

        except ValorNegativoError as e:
            print(f"[Error] {e}")
        except TipoInvalidoError as e:
            print(f"[Error de tipo] {e}")
        except CalculoInvalidoError as e:
            print(f"[Error general] {e}")

    def calcular_raiz_cuadrada(self, valor):
        """Calcula la raíz cuadrada de un valor."""
        try:
            if not isinstance(valor, (int, float)):
                raise TipoInvalidoError(valor)
            if valor < 0:
                raise ValorNegativoError(valor)
            resultado = math.sqrt(valor)
            print(f"Raíz cuadrada de {valor} = {resultado:.4f}")
            return resultado

        except ValorNegativoError as e:
            print(f"[Error] {e}")
        except TipoInvalidoError as e:
            print(f"[Error de tipo] {e}")
        except CalculoInvalidoError as e:
            print(f"[Error general] {e}")


def main():
    calc = CalculosNumericos()

    try:
        entrada = input("Ingrese un valor numérico: ")
        valor = float(entrada)
    except ValueError:
        raise TipoInvalidoError(entrada)

    calc.calcular_logaritmo(valor)
    calc.calcular_raiz_cuadrada(valor)


if __name__ == "__main__":
    main()