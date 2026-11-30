from . dark_spellbook import dark_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    for index in dark_ingredients:
        if (index in ingredients.lower()):
            return ("VALID")
    return ("INVALID")
