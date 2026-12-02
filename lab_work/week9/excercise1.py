class Rectangle():
    def __init__(self, h, w) -> None:
        self.width = w
        self.height = h


    def area(self):
        return self.width * self.height

    def perimiter(self):
        return (self.width * 2) + (self.height * 2)

    def display_info(self):
        return f'The rectange has a width of {self.width}, a height of {self.height}, an area of {self.area()} and a perimiter of {self.perimiter()}'


rectangle = Rectangle(5, 3)
print(f'The area of the rectangle is: {rectangle.area()} units squared')
print(f'The perimiter of the rectangle is: {rectangle.perimiter()}')
print(rectangle.display_info())
