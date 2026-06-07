class Automovil:
    
    def __init__(self, marca, modelo, color):
        self.marca = marca      
        self.modelo = modelo    
        self.color = color      

    def mostrar_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}, Color: {self.color}")

    def prende(self):
        print(f"El {self.marca} {self.modelo} está prendiendo... ¡Ruge el motor!")

auto1 = Automovil("Toyota", "Corolla", "Rojo")
auto2 = Automovil("Chevrolet", "Dmax", "Gris")

auto1.mostrar_info()
auto1.prende()

auto2.mostrar_info()
auto2.prende()