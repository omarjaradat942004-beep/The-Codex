

try:
    from alchemy.grimoire import dark_spellbook
    print(dark_spellbook.dark_spell_allowed_ingredients())
except ImportError:
    print("Your alchemist laboratory has just exploded!")
