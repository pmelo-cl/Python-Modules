def validate_ingredients(ingredients: str) -> str:
    valid_keywords = ["fire", "water", "earth", "air"]
    for keyword in valid_keywords:
        if keyword in ingredients:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
