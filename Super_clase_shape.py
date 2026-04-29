import math

class Shape:

    def compute_area(self):
        raise NotImplementedError ("Implementar metodo en subclase")
    
    def compute_perimeter(self):
        raise NotImplementedError ("Implementar metodo en subclase")
    
class Rectangle(Shape):

    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def get_width(self):
        return self.__width

    def set_width(self, width):
        self.__width = width

    def get_height(self):
        return self.__height

    def set_height(self, height):
        self.__height = height

    def compute_area(self):
        return self.__width * self.__height

    def compute_perimeter(self):
        return 2 * (self.__width + self.__height)
    
class Square(Shape):

    def __init__(self, side):
        self.__side = side

    def get_side(self):
        return self.__side

    def set_side(self, side):
        self.__side = side

    def compute_area(self):
        return self.__side ** 2

    def compute_perimeter(self):
        return 4 * self.__side
    
class Point:

    def __init__(self, x=0, y=0):
        self.__x = x
        self.__y = y

    def get_x(self):
        return self.__x

    def set_x(self, x):
        self.__x = x

    def get_y(self):
        return self.__y

    def set_y(self, y):
        self.__y = y

    def compute_distance(self, another_point):
        distx = self.__x - another_point.get_x()
        disty = self.__y - another_point.get_y()
        return math.sqrt(distx**2 + disty**2)
    
class Line:
    def __init__(self, start_point: Point, end_point: Point):
        self.__start_point = start_point
        self.__end_point = end_point
        self.__length = self.compute_length()

    def get_start_point(self):
        return self.__start_point

    def set_start_point(self, point: Point):
        self.__start_point = point
        self.__length = self.compute_length()

    def get_end_point(self):
        return self.__end_point

    def set_end_point(self, point: Point):
        self.__end_point = point
        self.__length = self.compute_length()

    def get_length(self):
        return self.__length

    def compute_length(self):
        return self.__start_point.compute_distance(self.__end_point)

class Shape:
    def __init__(self, vertices=None):
        self.__vertices = vertices if vertices else []
        self.__edges = self.__create_edges(self.__vertices)
        self.__inner_angles = []
        self.__is_regular = False

    def get_vertices(self):
        return self.__vertices

    def set_vertices(self, vertices):
        self.__vertices = vertices
        self.__edges = self.__create_edges(vertices)

    def get_edges(self):
        return self.__edges

    def get_inner_angles(self):
        return self.__inner_angles

    def set_inner_angles(self, angles):
        self.__inner_angles = angles

    def get_is_regular(self):
        return self.__is_regular

    def set_is_regular(self, regular: bool):
        self.__is_regular = regular

    def __create_edges(self, vertices):
        edges = []
        for i in range(len(vertices)):
            p1 = vertices[i]
            p2 = vertices[(i + 1) % len(vertices)]
            edges.append(Line(p1, p2))
        return edges
    
    def compute_area(self):
        raise NotImplementedError("Implementar metodo en subclase.")

    def compute_perimeter(self):
        raise NotImplementedError("Implementar metodo en subclase.")

    def compute_inner_angles(self):
        raise NotImplementedError("Implementar metodo en subclase.")
    
class Triangle(Shape):
    def __init__(self, vertices):
        if len(vertices) != 3:
            raise ValueError("Un triangulo debe tener tres vertices.")
        super().__init__(vertices)

    def compute_area(self):
        a = self.get_edges()[0].get_length()
        b = self.get_edges()[1].get_length()
        c = self.get_edges()[2].get_length()
        s = (a + b + c) / 2
        return math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    def compute_perimeter(self):
        return sum(edge.get_length() for edge in self.get_edges())
    
    def compute_inner_angles(self):
        a = self.get_edges()[0].get_length()
        b = self.get_edges()[1].get_length()
        c = self.get_edges()[2].get_length()

        angle_A = math.degrees(math.acos((b**2 + c**2 - a**2) / (2 * b * c)))
        angle_B = math.degrees(math.acos((a**2 + c**2 - b**2) / (2 * a * c)))
        angle_C = 180 - angle_A - angle_B

        return [angle_A, angle_B, angle_C]

class Equilateral(Triangle):
    def __init__(self, side):
        vertices = [
            Point(0, 0),
            Point(side, 0),
            Point(side/2, (math.sqrt(3)/2) * side)
        ]
        super().__init__(vertices)

class Isosceles(Triangle):
    def __init__(self, base, side):
        vertices = [
            Point(0, 0),
            Point(base, 0),
            Point(base/2, side)
        ]
        super().__init__(vertices)

class Scalene(Triangle):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        super().__init__([p1, p2, p3])

class TriRectangle(Triangle):
    def __init__(self, base, height):
        vertices = [
            Point(0, 0),
            Point(base, 0),
            Point(0, height)
        ]
        super().__init__(vertices)

        self.__base = base
        self.__height = height
    
    def compute_area(self):
        return (self.base * self.height) / 2