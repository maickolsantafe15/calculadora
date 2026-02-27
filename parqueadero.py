class Parqueadero:
    def __init__(self, hora_entrada, hora_salida, estado, cliente, carro):
        self.hora_entrada = hora_entrada
        self.hora_salida = hora_salida
        self.estado = estado
        self.cliente = cliente
        self.carro = carro
        self.puesto = carro.get_puesto()
        self.fecha_entrada = ""
        self.atributos = []

    def registrar_entrada(self):
        self.fecha_entrada = "20-02-2026"
        self.hora_entrada = "8:00 AM"
        self.estado = "ocupado"
        print("Entrada registrada a las 8:00 AM.")
#registro de salida (lo que mas me costó hacer)
    def registrar_salida(self, puesto_buscar):
        if self.estado == "ocupado":
            if self.puesto == puesto_buscar:
                self.hora_salida = "4:00 PM"
                self.estado = "libre"
                print("Salida registrada correctamente.")
                self.guardar()
            else:
                print("El puesto ingresado no coincide.")
        else:
            print("El puesto ya está libre.")

    def guardar(self):
        fila = f"|{self.puesto:^8}|{self.estado:^10}|{self.fecha_entrada:^15}|{self.hora_entrada:^15}|{self.hora_salida:^15}|"
        self.atributos.append(fila)

    def mostrar_info_p(self):
        print("\nREGISTRO".center(80))
        print("-" * 80)
        print(f"|{'Puesto':^8}|{'Estado':^10}|{'Fecha Entrada':^15}|{'Hora Entrada':^15}|{'Hora Salida':^15}|")
        print("-" * 80)
        for fila in self.atributos:
            print(fila)
        print("-" * 80)