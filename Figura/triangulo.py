import math
class Triangulo(object):
    def __init__(self):
        self.base=0
        self.altura=0
        
    def leerDatosTriangulo(self):
        self.base= float(input("Ingrese la base: "))
        self.altura= float(input("Ingrese la altura: "))
    
    def CalcularDatosTriangulo(self):
        self.area=((self.base)*(self.altura))/2
        
    def MostrarDatosTriangulo(self):
        print("Area:",self.area)