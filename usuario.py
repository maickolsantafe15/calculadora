class Usuario:
    def __init__(self, nombre_usuario, cedula_usuario):
        self.nombre_usuario = nombre_usuario
        self.cedula_usuario = cedula_usuario
        
    def get_nombre(self):
        return self.nombre_usuario
    
    def set_nombre(self, nombre_usuario):
        self.nombre_usuario = nombre_usuario
        
    def get_ID(self):
        return self.cedula_usuario
    
    def set_ID(self, cedula_usuario):
        self.cedula_usuario = cedula_usuario
        
    def mostrar_info(self):
        return f"Usuario: {self.nombre_usuario}, Cedula: {self.cedula_usuario}"