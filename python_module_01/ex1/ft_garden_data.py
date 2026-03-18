class Plant:
    def __init__(self, name, height:int, age:int):
        self.name = name
        self.height = height
        self.age = age

def main():
    plants = [
        Plant("rose", 50, 30),
        Plant("tulip", 30, 20),
        Plant("daisy", 40, 25)
    ]
    print("==Garden plant registry==")
    for p in plants:
        print(f"{p.name}: {p.height}cm, {p.age} days")

if __name__ == "__main__":
    main()