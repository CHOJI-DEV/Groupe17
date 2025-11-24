import os

# Couleurs ANSI
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"

def clean_number(value):
    """Nettoie un input tel que '50km', '5O', ' 70 ' et retourne un float."""
    cleaned = "".join(c for c in value if c.isdigit() or c == ".")
    return float(cleaned)

def clear():
    os.system("cls" if os.name == "nt" else "clear")