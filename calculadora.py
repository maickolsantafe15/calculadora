class Calculadora:
    def __init__(self, numero1, numero2):
        self.numero1 = numero1
        self.numero2 = numero2
        self.resultado_suma = self.sumar(self.numero1.get_numero(), self.numero2.get_numero())
        self.resultado_resta = self.restar(self.numero1.get_numero(), self.numero2.get_numero())
        self.resultado_multiplicacion = self.multiplicar(self.numero1.get_numero(), self.numero2.get_numero())
        self.resultado_division = self.dividir(self.numero1.get_numero(), self.numero2.get_numero())
        self.fecha = None

    def sumar(self, numero1, numero2):
        return numero1 + numero2
    
    def restar(self, numero1, numero2):
        return numero1 - numero2

    def multiplicar(self, numero1, numero2):
        return numero1 * numero2
    
    def dividir(self, numero1, numero2):
        if numero2 != 0:
            return numero1 / numero2
        else:
            return "Error: División por cero no permitida"

    def get_fecha(self):
        return self.fecha

    def set_fecha(self, fecha):
        self.fecha = fecha
        return self.fecha

    def mostrar_info(self):
        return (
            f"Numeros: {self.numero1.get_numero()} y {self.numero2.get_numero()} | "
            f"Suma: {self.resultado_suma} | Resta: {self.resultado_resta} | "
            f"Multiplicación: {self.resultado_multiplicacion} | División: {self.resultado_division}"
        )