class GardenError(Exception):
    """Error base para problemas del huerto."""
    pass


class PlantError(GardenError):
    """Error relacionado con las plantas."""
    pass


class WaterError(GardenError):
    """Error relacionado con el riego."""
    pass


class GardenManager:
    def __init__(self):
        self.plants = {}

    def add_plant(self, name, water, sun):
        if not name or not name.strip():
            raise PlantError("Plant name cannot be empty!")

        if water < 1 or water > 10:
            raise WaterError(
                f"Water level {water} is out of range (1-10)"
            )

        if sun < 2 or sun > 12:
            raise PlantError(
                f"Sunlight hours {sun} is out of range (2-12)"
            )

        self.plants[name] = {"water": water, "sun": sun}
        print(f"Added {name} successfully")

    def water_plants(self, plant_list=None):
        if plant_list is None:
            plant_list = list(self.plants.keys())

        print("Opening watering system")
        try:
            for plant in plant_list:
                if plant not in self.plants:
                    raise PlantError(
                        f"Plant '{plant}' not found in garden"
                    )
                print(f"Watering {plant} - success")
        except GardenError as e:
            print(f"Error during watering: {e}")
            raise
        finally:
            print("Closing watering system (cleanup)\n")

    def check_health(self, plant_name):
        if plant_name not in self.plants:
            raise PlantError(
                f"Plant '{plant_name}' not found"
            )

        data = self.plants[plant_name]
        water = data["water"]
        sun = data["sun"]

        if water > 10:
            raise WaterError(
                f"Water level {water} is too high (max 10)"
            )

        if water < 1:
            raise WaterError(
                f"Water level {water} is too low (min 1)"
            )

        if sun > 12:
            raise PlantError(
                f"Sunlight hours {sun} is too high (max 12)"
            )

        if sun < 2:
            raise PlantError(
                f"Sunlight hours {sun} is too low (min 2)"
            )

        return f"{plant_name}: healthy (water: {water}, sun: {sun})"


def test_garden_management():
    print("=== Garden Management System ===")
    manager = GardenManager()

    print("Adding plants to garden...")

    try:
        manager.add_plant("tomato", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    try:
        manager.add_plant("lettuce", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    try:
        manager.add_plant("", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    print("\nWatering plants...")

    try:
        manager.water_plants(["tomato", "lettuce"])
    except GardenError:
        pass

    print("Checking plant health...")

    manager.plants["lettuce"]["water"] = 15

    for plant in ["tomato", "lettuce"]:
        try:
            status = manager.check_health(plant)
            print(status)
        except GardenError as e:
            print(f"Error checking {plant}: {e}")

    print("\nTesting error recovery...")

    try:
        raise WaterError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("System recovered and continuing...")
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
