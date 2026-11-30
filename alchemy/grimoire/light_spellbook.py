from elements import create_fire, create_water
from .. elements import create_earth, create_air
from . light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> str:
    return (f"{create_earth()}, {create_air()},"
            f" {create_fire()}, {create_water()}")


def light_spell_record(spell_name: str, ingredients: str) -> str:
    if (validate_ingredients(ingredients) == "VALID"):
        return (f"{spell_name} recorded")
    else:
        return (f"{spell_name} rejected")
