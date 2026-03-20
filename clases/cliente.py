class Cliente:
    def __init__(self, nombre, direccion, documento):
        self.nombre = nombre
        self.direccion = direccion
        self.documento = documento
        self.historial_compras = []

    def actualizar_informacion(self, direccion=None, documento=None):
        if direccion:
            self.direccion = direccion
        if documento:
            self.documento = documento

    def registrar_compra(self, compra):
        self.historial_compras.append(compra)
    
    def mostrar_informacion(self):
        return f"Cliente: {self.nombre}, direccion: {self.direccion}, documento: {self.documento}"
    
    