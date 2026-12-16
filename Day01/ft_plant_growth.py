class Plant:
        def __init__(self, name, age, height):
            self.name = name
            self.age = age
            self.height = height
        def show(self):
            print(f"{self.name}: {self.height}cm, {self.age} days old")
        def grow(self):
            self.height = round(self.height + 0.8, 1)
        def add_age(self):
            self.age += 1
    
if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    Rose = Plant("Rose", 30, 25)
    for day in range(1, 8):
         print(f"=== Day {day} ===")
         Rose.grow()
         Rose.add_age()
         Rose.show()
    print(f"Growth this week: {round(0.8 * day, 1)}cm")
    