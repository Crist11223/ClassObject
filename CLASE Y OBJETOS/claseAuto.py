class Caballo:
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

    def mostrar_información(self):
          print("Nombre:",self.nombre)
          print( "Raza:", self.raza)
          print("Edad:", self.edad,"años")

    def esta_galopando(self):
          print(self.nombre + " está galopando.")

    
mi_caballo = Caballo("Thunderjan","Pura Sangre","6")
    
mi_caballo.esta_galopando()
mi_caballo.mostrar_información()
