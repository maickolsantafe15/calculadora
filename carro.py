class Carro:
    def __init__(self, placa, tipo, color, puesto):
        self.placa = placa
        self.tipo = tipo
        self.color = color
        self.puesto = puesto

    def set_placa(self, nueva_placa):
        self.placa = nueva_placa

    def get_placa(self):
        return self.placa

    def set_tipo(self, nuevo_tipo):
        self.tipo = nuevo_tipo

    def get_tipo(self):
        return self.tipo

    def set_color(self, nuevo_color):
        self.color = nuevo_color

    def get_color(self):
        return self.color

    def set_puesto(self, nuevo_puesto):
        self.puesto = nuevo_puesto

    def get_puesto(self):
        return self.puesto

    def mostrar_info_c(self):
        print(f"Placa del carro: {self.placa}")
        print(f"Tipo de carro: {self.tipo}")
        print(f"Color del carro: {self.color}")
        print(f"Puesto asignado: {self.puesto}")