def water_plants(plant_list: list) -> None:
    """
    Simula el riego de plantas. Abre el sistema, riega cada
    planta y cierra en finally.
    Si algún nombre de planta no es válido (None), lanza TypeError.
    """
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise TypeError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
    except TypeError as e:
        print(f"Error: {e}")
        raise
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    """Prueba el sistema de riego con casos normales y erróneos."""
    print("=== Garden Watering System ===")

    print("\nTesting normal watering...")
    try:
        water_plants(["tomato", "lettuce", "carrots"])
        print("Watering completed successfully!")
    except Exception:
        pass
    print("\nTesting with error...")
    try:
        water_plants(["tomato", None, "carrots"])
    except TypeError:
        print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
