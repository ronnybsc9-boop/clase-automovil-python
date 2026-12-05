# Tarea Semana 2 - Programacion Orientada a Objetos

class Automovil:
    def __init__(self, marca, modelo, anio, color):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.encendido = False
        self.velocidad = 0

    def encender(self):
        if not self.encendido:
            self.encendido = True
            print("El auto", self.marca, self.modelo, "esta encendido.")
        else:
            print("El auto ya estaba encendido.")

    def acelerar(self, aumento):
        if self.encendido:
            self.velocidad = self.velocidad + aumento
            print("Acelerando... Velocidad actual:", self.velocidad, "km/h")
        else:
            print("No puedes acelerar porque el auto esta apagado.")

    def frenar(self):
        self.velocidad = 0
        print("El auto se ha detenido.")

    def apagar(self):
        if self.velocidad > 0:
            print("Primero debes frenar antes de apagar el auto.")
        else:
            self.encendido = False
            print("El auto", self.marca, self.modelo, "se apago.")

    def mostrar_datos(self):
        print("Auto:", self.marca, self.modelo, "- Año:", self.anio, "- Color:", self.color)


# Creacion de objetos
auto1 = Automovil("Toyota", "Corolla", 2022, "Blanco")
auto2 = Automovil("Chevrolet", "Spark", 2019, "Rojo")

# Probando los metodos con el primer objeto
auto1.mostrar_datos()
auto1.acelerar(30)  # Prueba intentando acelerar apagado
auto1.encender()
auto1.acelerar(40)
auto1.acelerar(20)
auto1.frenar()
auto1.apagar()

print("--------------------------------")

# Probando los metodos con el segundo objeto
auto2.mostrar_datos()
auto2.encender()
auto2.acelerar(50)