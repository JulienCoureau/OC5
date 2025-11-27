def log_decorator(func):
    """Décorateur qui affiche un message avant et après l'exécution d'une fonction."""
    def wrapper():
        print("Début de l'exécution de la fonction.")
        func()
        print("Fin de l'exécution de la fonction.")
    return wrapper

@log_decorator
def function_test():
    print("Cette fonction ne prend pas d'arguments.")

function_test()
