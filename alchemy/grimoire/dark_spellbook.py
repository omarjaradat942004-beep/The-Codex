
from . dark_validator import dark_validate_ingredients

dark_ingredients = ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_allowed_ingredients() -> str:
    return ("bats, frogs, arsenic, eyeball")


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    if (dark_validate_ingredients(ingredients) == "VALID"):
        return (f"{spell_name} recorded")
    else:
        return (f"{spell_name} rejected")
