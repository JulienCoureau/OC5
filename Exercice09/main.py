class Rectangle:
    """Classe représentant un rectangle avec une largeur et une longueur."""
    
    def __init__(self, width, length):
        """
        Initialise un rectangle avec une largeur et une longueur.
        
        Args:
            width: La largeur du rectangle
            length: La longueur du rectangle
        """
        self.width = width
        self.length = length
    
    def calculate_area(self):
        """
        Calcule l'aire du rectangle.
        
        Returns:
            L'aire du rectangle (largeur * longueur)
        """
        return self.width * self.length
    
    def calculate_perimeter(self):
        """
        Calcule le périmètre du rectangle.
        
        Returns:
            Le périmètre du rectangle (2 * (largeur + longueur))
        """
        return 2 * (self.width + self.length)


# Test de la classe Rectangle
rectangle = Rectangle(5, 3)  # 5:width & 3:length
print("Largeur:", rectangle.width)
print("Longueur:", rectangle.length)
print("Aire:", rectangle.calculate_area())
print("Périmètre:", rectangle.calculate_perimeter())

