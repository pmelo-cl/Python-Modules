import math


def create_position(x, y, z):
    """Create a 3D position as an immutable tuple."""
    return tuple((x, y, z))


def calculate_distance(pos1, pos2):
    """Calculate Euclidean distance between two 3D positions."""
    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def parse_coordinates(coord_string):
    """Parse a comma-separated coordinate string into a tuple."""
    parts = coord_string.split(",")
    return tuple((int(p) for p in parts))


def demonstrate_unpacking(position):
    """Demonstrate tuple unpacking with a 3D position."""
    x, y, z = position
    print("Unpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


def main():
    """Run the Game Coordinate System demonstration."""
    print("=== Game Coordinate System ===")

    origin = create_position(0, 0, 0)
    spawn = create_position(10, 20, 5)
    print(f"Position created: {spawn}")
    dist = calculate_distance(origin, spawn)
    print(f"Distance between {origin} and {spawn}: {round(dist, 2)}")

    coord_str = "3,4,0"
    print(f'\nParsing coordinates: "{coord_str}"')
    try:
        parsed = parse_coordinates(coord_str)
        print(f"Parsed position: {parsed}")
        dist2 = calculate_distance(origin, parsed)
        print(f"Distance between {origin} and {parsed}: {round(dist2, 1)}")
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: ValueError, Args: {e.args}")

    bad_str = "abc,def,ghi"
    print(f'\nParsing invalid coordinates: "{bad_str}"')
    try:
        parse_coordinates(bad_str)
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: ValueError, Args: {e.args}")
    try:
        print()
        demonstrate_unpacking(parsed)
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: ValueError, Args: {e.args}")


if __name__ == "__main__":
    main()
