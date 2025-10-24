class Animal:
    def __init__(self, nombre, alimentacion, esp_vida, habitad):
        self.nombre = nombre
        self.alimentacion = alimentacion
        self.esp_vida = esp_vida
        self.habitad = habitad

# Subclase Mamifero
class Mamifero(Animal):
    def __init__(self, nombre, alimentacion, esp_vida, habitad, pelaje, Tgestacion, FormaDarLeche):
        super().__init__(nombre, alimentacion, esp_vida, habitad)
        self.pelaje = pelaje
        self.Tgestacion = Tgestacion
        self.FormaDarLeche = FormaDarLeche
    def descripcion(self):
        return f"{self.nombre}\nEs un mamífero\nSu alimentacion es principalmente {self.alimentacion}\nTiene un pelaje {self.pelaje}\nUna gestación de {self.Tgestacion} mes/es\nTiene una media de vida de {self.esp_vida} años\nDan leche a sus crias {self.FormaDarLeche}\nVive en {self.habitad}."

# Subclase Reptil
class Reptil(Animal):
    def __init__(self, nombre, alimentacion, esp_vida, habitad, escamas, metodo_reproduccion):
        super().__init__(nombre, alimentacion, esp_vida, habitad)
        self.escamas = escamas
        self.metodo_reproduccion = metodo_reproduccion

    def descripcion(self):
        # Sobreescribimos la descripcion para Reptiles
        return f"{self.nombre}\nEs un reptil \nSu dieta es {self.alimentacion} \nSu piel esta cubierta con escamas {self.escamas}\nSu método de reproducción es {self.metodo_reproduccion}\nTiene una media de vida de {self.esp_vida} años\nVive en {self.habitad}."

# Subclase Ave
class Ave(Animal):
    def __init__(self, nombre, alimentacion, esp_vida, habitad, tipo_plumas, capacidad_volar):
        super().__init__(nombre, alimentacion, esp_vida, habitad)
        self.tipo_plumas = tipo_plumas
        self.capacidad_volar = capacidad_volar

    def descripcion(self):
        return f"{self.nombre}\nEs un ave\nSu dieta es {self.alimentacion}\nTiene plumas {self.tipo_plumas} \n{'Puede' if self.capacidad_volar else 'no puede'} volar \nTiene una media de vida de {self.esp_vida} años \nVive en {self.habitad}."


mamiferos = [
    Mamifero("Perro", "Carnívora", 15,"Multples lugares, principalmente aquellos con humanos","Corto" , 9 , "a travez de sus pezones"),
    Mamifero("Ornitorrinco", "Carnívora", 16, "sistemas de agua dulce en Australia","Corto, de doble capa" , "poco mas de 1","Secretandola a travez de su piel" ),
    Mamifero("Orca", "Carnívoro", "de 50 a 90", "Océanos", "Inexistente, su piel es suave y gruesa", "15 - 18 ", "expulsandola por sus musculos")
]

reptiles = [
    Reptil("Cocodrilo", "Carnívora", 70, "Ríos y pantanos", "duras, usualmente hexagonales", "Ovíparo, la mayoria ponen huevos")
]

aves = [
    Ave("Cóndor", "Carnívora", 50, "Montañas,a lo largo de la Cordillera de los Andes", "Largas, rigidas y aerodinamicas", True),
    Ave("Pinguino", "Carnívora", "15 - 20", "el Polo Sur, en al antartida", "impermeables, pequeñas y densas", False)
]

# ======== INTERACCIÓN CON EL USUARIO ========
print("===== ANIMALES =====")
print("Escoge un tipo de animal (1-3):")
print("1. Mamíferos")
print("2. Reptiles")
print("3. Aves")

opcion = input("Opción: ")

if opcion == "1":
    lista = mamiferos
    tipo = "mamífero"
elif opcion == "2":
    lista = reptiles
    tipo = "reptile"
elif opcion == "3":
    lista = aves
    tipo = "ave"
else:
    print("Opción no válida.")
    exit()

print(f"\nHas elegido {tipo}s. Elige uno para ver su descripción:")
for i, animal in enumerate(lista, start=1):
    print(f"{i}. {animal.nombre}")

eleccion = int(input("Número: ")) - 1

if 0 <= eleccion < len(lista):
    print("\n=== DESCRIPCIÓN ===")
    print(lista[eleccion].descripcion())
else:
    print("Selección inválida.")