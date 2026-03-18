def check_temperature(temp_str: str):
    """
    Convierte una cadena a entero y valida que esté en el
    rango agrícola (0-40).
    Retorna (temperatura, None) si es válido, o (None, mensaje_error) si no.
    """
    try:
        temp = int(temp_str)
    except ValueError:
        return None, f"'{temp_str}' is not a valid number"

    if temp < 0:
        return None, f"{temp}°C is too cold for plants (min 0°C)"
    if temp > 40:
        return None, f"{temp}°C is too hot for plants (max 40°C)"

    return temp, None


def test_temperature_input() -> None:
    """Prueba la función check_temperature con diferentes entradas."""
    print("=== Garden Temperature Checker ===")

    test_cases = ["25", "abc", "100", "-50"]

    for temp_str in test_cases:
        print(f"\nTesting temperature: {temp_str}")
        result, error = check_temperature(temp_str)
        if error is None:
            print(f"Temperature {result}°C is perfect for plants!")
        else:
            print(f"Error: {error}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
