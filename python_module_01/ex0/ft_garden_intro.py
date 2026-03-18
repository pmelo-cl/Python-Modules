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

def main():
    nombre = "rose"
    altura = "0,5m"
    edad = "30 days"
    print("==Welcome to My Garden==")
    print(f"Plant: {nombre}\nHeight: {altura}\nAge: {edad}\n")
    print("==End of the program==")


if __name__ == "__main__":
    main()