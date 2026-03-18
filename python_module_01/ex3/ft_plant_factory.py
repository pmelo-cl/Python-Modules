class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        return f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"

def plant_creator (name:str, height:int, age:int)-> Plant:
    return Plant(name, height, age)

def main():
    i = 0
    data = [
        ("Sunflower", 10, 5),
        ("Rose", 20, 10),
        ("Oak", 5, 1),
        ("Cactus", 14, 7),
        ("Fern", 30, 40)
        ]
    print("== Plant factory output ==")
    while i < 5:
        plant = plant_creator(data[i][0], data[i][1], data[i][2])
        print(f"Created: {plant.name} ({plant.height}cm, {plant.age} days)")
        i += 1
    print(f"Total plants created: {i}")

if __name__ == "__main__":
    main()