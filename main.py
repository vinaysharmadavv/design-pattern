from shape_factory import ShapeFactory

def main():
    factory = ShapeFactory()

    for shape_name in ["circle", "square", "triangle"]:
        shape = factory.get_shape(shape_name)
        shape.draw()

if __name__ == "__main__":
    main()
