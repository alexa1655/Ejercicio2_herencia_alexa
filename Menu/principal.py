
from Figura.circulo import Circulo
from Figura.triangulo import Triangulo
from Figura.figura import Figura

def menu_principal():
    fig =Figura()
    tri =Triangulo()
    circ =Circulo()
 
    while True:
        print("::Menu::")
        print("1. Circulo")
        print("2. Triangulo")
        print("3. Salir")
        OP= int(input("Ingrese la opcion: "))
        match(OP):
            case 1:
                fig.leerDatosCirculo()
                fig.leerDatosFigura()
                fig.CalcularDatosCirculo()
                fig.MostrarDatosCirculo()
                print()
            case 2:
                fig.leerDatosTriangulo()
                fig.leerDatosFigura()
                fig.CalcularDatosTriangulo
                fig.MostrarDatosTriangulo()
                print()
            case 3:
                print("Hasta pronto...")
                break
            case _:
                print("Valor invalido, intente de nuevo")
        

    