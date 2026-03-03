from Figura.circulo import Circulo
from Figura.triangulo import Triangulo

class Figura(Circulo, Triangulo):
    def __init__(self):
        self.nombre= ""
        self.color= ""
        
    def leerDatosFigura(self):
        self.nombnre= input("Nombre: ")
        self.color= input("Color: ")
        
    def MostrarDatosFigura(self):
        print(self.nombre, self.color)