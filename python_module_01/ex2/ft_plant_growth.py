class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        self.initial_height = height

    def grow(self, amount: int):
        self.height += amount

    def age_plant(self):
        self.age += 1

    def get_info(self) -> str:
        return f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"

    def get_growth_this_week(self) -> int:
        return self.height - self.initial_height


def simulate_day(plants: list, day_number: int):
    print(f"=== Day {day_number} ===")
    for plant in plants:
        plant.grow(1)
        plant.age_plant()
        print(plant.get_info())


def simulate_week(plants: list):
    print("=== Day 1 ===")
    for plant in plants:
        print(plant.get_info())
    
    print()
    
    for day in range(2, 8):
        simulate_day(plants, day)
        if day < 7:
            print()
    
    print("\n=== Growth this week ===")
    for plant in plants:
        growth = plant.get_growth_this_week()
        print(f"{plant.name.capitalize()} grew +{growth}cm")


def main():
    plants = [
        Plant("rose", 25, 30),
        Plant("tulip", 15, 20),
        Plant("daisy", 10, 15)
    ]
    
    simulate_week(plants)


if __name__ == "__main__":
    main()