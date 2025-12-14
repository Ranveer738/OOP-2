PI = 3.14

class Shape:
    def area(self):
        print("Area formula not defined for base Shape.")
        return None

    def volume(self):
        print("Volume formula not defined for base Shape.")
        return None


class Cuboid(Shape):
    def __init__(self, height, width, length):
        self.height = height
        self.width = width
        self.length = length

    def area(self):
        return 2 * (self.length*self.width + self.width*self.height + self.length*self.height)

    def volume(self):
        return self.length * self.width * self.height


class Cylinder(Shape):
    def __init__(self, height, radius):
        self.height = height
        self.radius = radius

    def area(self):
        return 2 * PI * self.radius * (self.radius + self.height)

    def volume(self):
        return PI * self.radius * self.radius * self.height


class Cone(Shape):
    def __init__(self, slant_height, radius):
        self.slant_height = slant_height
        self.radius = radius

    def area(self):
        return PI * self.radius * (self.radius + self.slant_height)

    def volume(self):
        return (1/3) * PI * self.radius * self.radius * self.slant_height


# MAIN
if __name__ == "__main__":
    
    slant_height = float(input("Enter slant height of cone: "))
    radius2 = float(input("Enter radius of cone: "))
    
    height_cyl = float(input("Enter height of cylinder: "))
    radius_cyl = float(input("Enter radius of cylinder: "))

    height_cub = float(input("Enter height of cuboid: "))
    width_cub = float(input("Enter width of cuboid: "))
    length_cub = float(input("Enter length of cuboid: "))

    cuboid = Cuboid(height_cub, width_cub, length_cub)
    cylinder = Cylinder(height_cyl, radius_cyl)
    cone = Cone(slant_height, radius2)

    shapes = [cuboid, cylinder, cone]

    for shape in shapes:
        print("--------------------------------------")
        print(f"{shape.__class__.__name__} Area  : {shape.area()}")
        print(f"{shape.__class__.__name__} Volume: {shape.volume()}")
