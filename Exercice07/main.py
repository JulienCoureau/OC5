def square(number):
    """
    Calcule le carré d'un nombre.
    
    Args:
        number: Le nombre à élever au carré (int ou float)
    
    Returns:
        Le carré du nombre si le paramètre est valide, None sinon
    """
    if not isinstance(number, (int, float)):
        print("Le paramètre doit être un nombre !")
        return None
    
    return number ** 2


# Tests
print(square(5))
print(square(3.5))
print(square("texte"))
print(square([1, 2]))