class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.__height = height
        self.__age = age


    def get_info(self) -> str:
        return f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"

    @property
    def age(self):
        return self.__age
    
    @property
    def height(self):
        return self.__height
    
    def set_age(self, new_age):
        if(new_age > 0):
            self.__age = new_age
            print(f"Age updated: {self.age} days [OK]")
        else:
            print(f"Invalid operation atempted: age {new_age} days [REJECTED]")
            print("Negative age rejected")
    
    def set_height(self, new_height):
        if(new_height > 0):
            self.__height = new_height
            print(f"Height updated: {self.height}cm [OK]")
        else:
            print(f"Invalid operation atempted: Height {new_height}cm [REJECTED]")
            print("Negative height rejected")

def create_plant (name:str, height:int, age:int)-> Plant:
    return Plant(name, height, age)


def main():
    i = 0
    data = [("Sunflower", 10, 5)]
    plant = create_plant(data[i][0], data[i][1], data[i][2])
    print("== Garden Security System ==")
    print(f"Plant created: {plant.name}")
    print(f"Current plant: {plant.get_info()}")
    plant.set_age(25)
    plant.set_height(50)
    print()
    plant.set_height(-10)
    print()
    print(f"Current plant: {plant.get_info()}")

if __name__ == "__main__":
    main()