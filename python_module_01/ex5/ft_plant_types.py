class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.__height = height
        self.__age = age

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

    def get_info(self) -> str:
        return f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"

class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str):
        super().__init__(name, height, age)
        self.__color = color
        
    @property
    def color(self):
        return self.__color
    
    def set_color(self, new_color):
        self.__color = new_color
        print(f"Color updated: {self.color}cm [OK]")
    
    def bloom(self):
        print(f"{self.name} is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name:str, height:int, age:int, trunk_diameter:int):
        super().__init__(name, height, age)

        self.__trunk_diameter = trunk_diameter

    @property
    def trunk_diameter(self):
        return self.__trunk_diameter
    
    def set_trunk_diameter(self, new_trunk_diameter):
        if(new_trunk_diameter > 0):
            self.__trunk_diameter = new_trunk_diameter
            print(f"Trunk iameter updated: {self.trunk_diameter}cm [OK]")
        else:
            print(f"Invalid operation atempted: Trunk diameter {new_trunk_diameter}cm [REJECTED]")
            print("Negative trunk diameter rejected")
        
    def produce_shade(self):
        area = ((self.trunk_diameter * self.trunk_diameter)* 3.1416)/4
        print(f"{self.name} provides {area} square meters of shade")
        

class Vegetable(Plant):
    def __init__(self, name:str, height:int, age:int, harvest_season:str, nutritional_value:str):
        super().__init__(name, height, age)
        self.__harvest_season = harvest_season
        self.__nutritional_value = nutritional_value
    
    @property
    def harvest_season(self):
        return self.__harvest_season
    
    @property
    def nutritional_value(self):
        return self.__nutritional_value
    
    def set_harvest_season(self, new_harvest_season):
        self.__harvest_season = new_harvest_season
        print(f"Color updated: {self.color}cm [OK]")

    def set_nutritional_value(self, new_nutritional_value):
        if(new_nutritional_value > 0):
            self.__nutritional_value = new_nutritional_value
            print(f"Trunk iameter updated: {self.nutritional_value}cm [OK]")
        else:
            print(f"Invalid operation atempted: Nutritional value {new_nutritional_value}kcal [REJECTED]")
            print("Negative nutritional value rejected")

def main():
    print("== GARDEN PLANTS TYPES ==")
    print("")
    rose = Flower("Rose", 25, 30, "red")
    print(f"{rose.name} (Flower): {rose.height}cm, {rose.age} days,{rose.color} color")
    rose.bloom()
    print("")
    oak = Tree("Oak", 500, 1825, 50)
    print(f"{oak.name} (Tree): {oak.height}cm, {oak.age} days,{oak.trunk_diameter}cm diameter")
    oak.produce_shade()
    print("")
    tomatoe = Vegetable("Tomatoe", 80, 90, "summer", "vitamin  C")
    print(f"{tomatoe.name} (Tree): {tomatoe.height}cm, {tomatoe.age} days,{tomatoe.harvest_season} harvest")
    print(f"{tomatoe.name} is rich in {tomatoe.nutritional_value}")

if __name__ == "__main__":
    main()