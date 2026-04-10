## Programacion Orientada a Objetos (OOP => Object Oriented Programming)

Se basa en dos premisas:

1. Clases -> Plantillas 
2. Objetos -> Instancias de esas Clases

- Clase Persona

```python
class Persona:
    pass
```

- Objeto (Instancia)
```python
persona1 = Persona()
```

## Atributos y Métodos

```python
class Persona:
    def __init__(self, nombre, edad): # constructor
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        return f"Hola, soy {self.nombre}"

p = Persona("Luis", 44) # __init__
print(p.saludar()) # Hola, soy Luis

```

### Conceptos Claves en OOP

1. Encapsulamiento

```python

class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

```

2. Abstracción

```python

class Auto:
    def encender(self):
        print("Auto encendido")

a = Auto()
a.encerder()

```

3. Herencia

```python

class Animal:
    def hablar(self)
        print("Hacer un sonido")

class Perro(Animal):
    def hablar(self):
        print("Ladrar")

class Gato(Animal):
    def hablar(self):
        print("Maullar")

class Figura:
    def area(self):
        print("Calcular Area")

class Cuadrado(Figura):
    def area(self, lado, lado):
        print("lado x lado")

class Triangulo(Figura):
    def area(self, base, altura):
        print("base * altura / 2)

```

4. Polimorfismo

```python

class Figura:
    def area(self):
        print("Calcular Area")

class Cuadrado(Figura):
    def area(self, lado, lado):
        print("lado x lado")

class Triangulo(Figura):
    def area(self, base, altura):
        print("base * altura / 2)

f = Figura()
c = Cuadrado()
t = Triangulo()

f.area()
c.area(10)
t.area(10, 10)

```


### Atributos Privados (convencion)

```python

class Usuario:
    def __init__(self):
        self.publico = "publico" # Public
        self._protegido = "protegido" # Protected
        self.__privado = "privado" # Private

```

- Ejemplo más Real

```python

class Producto:
    def __init__(self, nombre, precio)
        self.nombre = nombre
        self.precio = precio

    def aplicar_descuento(self, porcentaje)
        self.precio = self.precio - ((self.precio * porcentaje) / 100)


class ProductoDigital(Producto):
    def __init__(self, nombre, precio, licencia):
        # llamada al constructor padre para inicializar nombre y precio
        super().__init__(nombre, precio) 

        # Inicializamos el atributo propio de la clase ProductoDigital
        self.licencia = licencia



pd = ProductoDigital("Windows 11", 20000, "O")
pd.aplicar_descuento(10)
print(pd.precio)

```
