
class Animal:

    def eat(self):
        print("Animals eat food")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


class Cat(Animal):

    def meow(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.eat()
dog.bark()

cat.eat()
cat.meow()
