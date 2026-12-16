def ft_garden_data():
    class Plant:
        def __init__(self, name, age, height):
            self.name = name
            self.age = age
            self.height = height
        def show(self):
            print(f"{self.name}: {self.height}cm, {self.age} days old")
    Rose = Plant("Rose", 30, 25)
    Sunflower = Plant("Sunflower", 45, 80)
    Cactus = Plant("Cactus", 120, 15)

    Rose.show()
    Sunflower.show()
    Cactus.show()
if __name__ == "__main__":
    ft_garden_data()
