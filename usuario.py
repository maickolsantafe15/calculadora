class Usuario:
    def __init__(self, nombre, cedula, tipo_usuario):
        self.nombre = nombre
        self.cedula = cedula
        self.tipo_usuario = tipo_usuario

    def set_nombre_usuario(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    def get_nombre_usuario(self):
        return self.nombre

    def set_cedula_usuario(self, nueva_cedula):
        self.cedula = nueva_cedula

    def get_cedula_usuario(self):
        return self.cedula

    def set_tipo_usuario(self, nuevo_tipo_usuario):
        self.tipo_usuario = nuevo_tipo_usuario

    def get_tipo_usuario(self):
        return self.tipo_usuario

    def mostrar_info(self):
        print(f"Nombre del usuario: {self.nombre}")
        print(f"Cédula del usuario: {self.cedula}")
        print(f"Tipo de usuario: {self.tipo_usuario}")