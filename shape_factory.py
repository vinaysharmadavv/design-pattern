from circle import Circle
from square import Square
from triangle import Triangle

class ShapeFactory:
    _shapes = {
        "circle": Circle,
        "square": Square,
        "triangle": Triangle
    }

    @staticmethod
    def get_shape(shape_type: str):
        shape_class = ShapeFactory._shapes.get(shape_type.lower())
        if not shape_class:
            raise ValueError(f"Unknown shape type: {shape_type}")
        return shape_class()
