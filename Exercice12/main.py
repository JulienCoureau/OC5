class Book:
    """Représente un livre avec un titre, un auteur et une année de publication."""
    
    def __init__(self, title, author, year):
        """
        Initialise un livre.
        
        Args:
            title (str): Le titre du livre
            author (str): L'auteur du livre
            year (int): L'année de publication
        """
        self.title = title
        self.author = author
        self.year = year


class Library:
    """Représente une bibliothèque avec des livres disponibles et empruntés."""
    
    def __init__(self):
        """Initialise une bibliothèque vide."""
        self.books = []
        self.borrowed_books_list = []
    
    def add_book(self, book):
        """
        Ajoute un livre à la bibliothèque.
        
        Args:
            book (Book): Le livre à ajouter
        """
        self.books.append(book)
        print(f"Le livre '{book.title}' a été ajouté à la bibliothèque.")
    
    def remove_book(self, book_title):
        """
        Supprime un livre de la bibliothèque.
        
        Args:
            book_title (str): Le titre du livre à supprimer
        """
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                print(f"Le livre '{book_title}' a été supprimé de la bibliothèque.")
                return
        print(f"Le livre '{book_title}' n'a pas été trouvé dans la bibliothèque.")
    
    def borrow_book(self, book_title):
        """
        Emprunte un livre de la bibliothèque.
        
        Args:
            book_title (str): Le titre du livre à emprunter
        """
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                self.borrowed_books_list.append(book)
                print(f"Vous avez emprunté le livre '{book_title}'.")
                return
        print(f"Le livre '{book_title}' n'est pas disponible.")
    
    def return_book(self, book_title):
        """
        Rend un livre emprunté à la bibliothèque.
        
        Args:
            book_title (str): Le titre du livre à rendre
        """
        for book in self.borrowed_books_list:
            if book.title == book_title:
                self.borrowed_books_list.remove(book)
                self.books.append(book)
                print(f"Vous avez rendu le livre '{book_title}'.")
                return
        print(f"Le livre '{book_title}' n'est pas dans vos livres empruntés.")
    
    def available_books(self):
        """
        Renvoie la liste des titres des livres disponibles.
        
        Returns:
            list: Liste des titres des livres disponibles
        """
        return [book.title for book in self.books]
    
    def borrowed_books(self):
        """
        Renvoie la liste des titres des livres empruntés.
        
        Returns:
            list: Liste des titres des livres empruntés
        """
        return [book.title for book in self.borrowed_books_list]


# Exemple d'utilisation
if __name__ == "__main__":
    # Créer une bibliothèque
    library = Library()
    
    # Créer des livres
    book1 = Book("1984", "George Orwell", 1949)
    book2 = Book("Le Petit Prince", "Antoine de Saint-Exupéry", 1943)
    book3 = Book("Harry Potter", "J.K. Rowling", 1997)
    
    # Ajouter des livres à la bibliothèque
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    
    # Afficher les livres disponibles
    print("\nLivres disponibles:", library.available_books())
    
    # Emprunter un livre
    library.borrow_book("1984")
    
    # Afficher les livres disponibles et empruntés
    print("\nLivres disponibles:", library.available_books())
    print("Livres empruntés:", library.borrowed_books())
    
    # Rendre un livre
    library.return_book("1984")
    
    # Afficher les livres disponibles et empruntés
    print("\nLivres disponibles:", library.available_books())
    print("Livres empruntés:", library.borrowed_books())
