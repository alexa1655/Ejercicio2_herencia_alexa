import math
class Circulo(object):
    def __init__(self):
        self.radio=0
        
    def leerDatosCirculo(self):
        self.radio= float(input("Ingrese el radio: "))
    
    def CalcularDatosCirculo(self):
         self.area=(math.pi)*(self.radio**2)
        
    def MostrarDatosCirculo(self):
        print("Area:", self.area)