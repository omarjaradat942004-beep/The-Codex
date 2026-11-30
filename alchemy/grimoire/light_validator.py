

def validate_ingredients(ingredients: str) -> str:
    ingredients_list: list[str] = ["earth", "air", "fire", "water"]
    for index in ingredients_list:
        if (index in ingredients.lower()):
            return ("VALID")
    return ("INVALID")
