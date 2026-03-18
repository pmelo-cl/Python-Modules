def check_plant_health(plant_name: str,
                       water_level: int, sunlight_hours: int) -> str:
    """
    Verifica que los parámetros de la planta sean válidos.
    Lanza ValueError con mensajes específicos si algo falla.
    """
    if not plant_name or not plant_name.strip():
        raise ValueError("Plant name cannot be empty!")

    if water_level < 1 or water_level > 10:
        if water_level < 1:
            raise ValueError(f"Water level {water_level} is too low (min 1)")
        else:
            raise ValueError(f"Water level {water_level} is too high (max 10)")

    if sunlight_hours < 2 or sunlight_hours > 12:
        if sunlight_hours < 2:
            raise ValueError(f"Sunlight hours {sunlight_hours} is too "
                             "low (min 2)")
        else:
            raise ValueError(f"Sunlight hours {sunlight_hours} is too high "
                             "(max 12)")

    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks() -> None:
    """Prueba la función check_plant_health con diferentes entradas."""
    print("=== Garden Plant Health Checker ===")

    print("\nTesting good values...")
    try:
        result = check_plant_health("tomato", 5, 8)
        print(result)
    except ValueError as e:
        print(f"Error: {e}")

    test_cases = [
        ("empty plant name", "", 5, 8),
        ("bad water level", "tomato", 15, 8),
        ("bad sunlight hours", "tomato", 5, 0),
    ]

    for test_case, name, water, sun in test_cases:
        print(f"\nTesting {test_case}...")
        try:
            result = check_plant_health(name, water, sun)
            print(result)
        except ValueError as e:
            print(f"Error: {e}")

    print("\nAll error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
