class GardenError(Exception):
    """Error base para problemas del huerto."""
    pass


class PlantError(GardenError):
    """Error relacionado con las plantas."""
    pass


class WaterError(GardenError):
    """Error relacionado con el riego."""
    pass


def cause_plant_error() -> None:
    """Lanza un PlantError."""
    raise PlantError("The tomato plant is wilting!")


def cause_water_error() -> None:
    """Lanza un WaterError."""
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    """Prueba la creación y captura de errores personalizados."""
    print("=== Custom Garden Errors Demo ===")

    print("\nTesting PlantError...")
    try:
        cause_plant_error()
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        cause_water_error()
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    for func in (cause_plant_error, cause_water_error):
        try:
            func()
        except GardenError as e:
            print(f"Caught a garden error: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
