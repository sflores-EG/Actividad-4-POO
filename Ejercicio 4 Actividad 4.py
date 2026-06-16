class ErrorEquipo(Exception):
    """Excepción base para errores del equipo."""
    pass

class EquipoLlenoError(ErrorEquipo):
    """Se lanza cuando el equipo ya está completo."""
    def __init__(self):
        super().__init__("El equipo está completo. No se pudo agregar programador.")

class NombreConDigitosError(ErrorEquipo):
    """Se lanza cuando el nombre contiene dígitos."""
    def __init__(self, campo):
        super().__init__(f"El nombre '{campo}' no puede tener dígitos.")

class NombreDemasiadoLargoError(ErrorEquipo):
    """Se lanza cuando el nombre supera 20 caracteres."""
    def __init__(self, campo):
        super().__init__(f"'{campo}' supera los 20 caracteres permitidos.")

class Programador:
    """Modela un integrante del equipo de maratón."""

    def __init__(self, nombre, apellidos):
        self.__nombre = nombre
        self.__apellidos = apellidos

    def get_nombre(self):
        return self.__nombre

    def get_apellidos(self):
        return self.__apellidos

    def __str__(self):
        return f"{self.__nombre} {self.__apellidos}"

class EquipoMaratonProgramacion:
    """Modela un equipo de maratón de programación."""

    MAXIMO = 3 

    def __init__(self, nombre_equipo, universidad, lenguaje):
        self.__nombre_equipo = nombre_equipo
        self.__universidad = universidad
        self.__lenguaje = lenguaje
        self.__programadores = []
        self.__tamanio = 0

    def esta_lleno(self):
        """Verifica si el equipo ya tiene 3 programadores."""
        return self.__tamanio == self.MAXIMO

    def anadir(self, programador):
        """Agrega un programador al equipo."""
        if self.esta_lleno():
            raise EquipoLlenoError()
        self.__programadores.append(programador)
        self.__tamanio += 1
        print(f"✓ Programador '{programador}' agregado correctamente.")

    @staticmethod
    def validar_campo(campo):
        """Valida que el campo no tenga dígitos y no supere 20 caracteres."""
        for c in campo:
            if c.isdigit():
                raise NombreConDigitosError(campo)
        if len(campo) > 20:
            raise NombreDemasiadoLargoError(campo)

    def __str__(self):
        info = f"\nEquipo: {self.__nombre_equipo}\n"
        info += f"Universidad: {self.__universidad}\n"
        info += f"Lenguaje: {self.__lenguaje}\n"
        info += f"Integrantes ({self.__tamanio}/{self.MAXIMO}):\n"
        for p in self.__programadores:
            info += f"  - {p}\n"
        return info

def main():
    print("=== REGISTRO DE EQUIPO DE MARATÓN ===")

    nombre = input("Nombre del equipo: ")
    universidad = input("Universidad: ")
    lenguaje = input("Lenguaje de programación: ")

    equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje)

    print("\nDatos de los integrantes del equipo:")

    for i in range(3):
        print(f"\n--- Integrante {i + 1} ---")
        while True:
            try:
                nombre_prog = input("Nombre: ")
                EquipoMaratonProgramacion.validar_campo(nombre_prog)

                apellido_prog = input("Apellidos: ")
                EquipoMaratonProgramacion.validar_campo(apellido_prog)

                programador = Programador(nombre_prog, apellido_prog)
                equipo.anadir(programador)
                break

            except NombreConDigitosError as e:
                print(f"[Error] {e} Intente de nuevo.")
            except NombreDemasiadoLargoError as e:
                print(f"[Error] {e} Intente de nuevo.")
            except EquipoLlenoError as e:
                print(f"[Error] {e}")
                break

    print(equipo)

if __name__ == "__main__":
    main()
