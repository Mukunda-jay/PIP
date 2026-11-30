
class Circle:

    def area(self, radius):
        return 3.14 * radius * radius


class Rectangle:

    def area(self, length, width):
        return length * width


circle = Circle()
rectangle = Rectangle()

print("Circle Area:", circle.area(5))
print("Rectangle Area:", rectangle.area(10, 5))
