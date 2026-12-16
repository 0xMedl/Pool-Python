def ft_garden_factory():
    class Plant:
        def __init__(self, name, age, height):
            self.name = name
            self.age = age
            self.height = height
        def show(self):
            print(f"Created: {self.name}: {self.height}cm, {self.age} days old")
    Rose = Plant("Rose", 30, 25)
    Sunflower = Plant("Sunflower", 45, 80)
    Cactus = Plant("Cactus", 90, 5)
    Oak = Plant("Oak", 365, 200)
    Fern = Plant("Fern", 120, 15)

    print("=== Plant Factory Output ===")
    Rose.show()
    Oak.show()
    Cactus.show()
    Sunflower.show()
    Fern.show()
    
if __name__ == "__main__":
    ft_garden_factory()
