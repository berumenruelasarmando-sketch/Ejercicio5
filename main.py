from herencia2.circulo import Circulo
from herencia2.triangulo import Triangulo
from herencia2.rectangulo import Rectangulo

def main():

    c = Circulo("verde", 2)
    c.dibujar()
    c.mostrar()
    print(c.obtenerColor())

    print("-------------------")

    t = Triangulo("rojo", 3,5)
    t.dibujar()
    t.mostrar()
    print(t.obtenerColor())

    print("-------------------")

    r = Rectangulo("azul", 3, 2, 9, 7)
    r.dibujar()
    r.mostrar()
    print(r.obtenerColor())

if __name__ == "__main__":
    main()