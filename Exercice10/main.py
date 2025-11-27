class Person:
    """Représente une personne avec un nom et un âge."""

    def __init__(self, name, age):
        """
        Initialise une personne.

        Args:
            name (str): Le nom de la personne.
            age (int): L'âge de la personne.
        """
        self.name = name
        self.age = age

    def display_details(self):
        """Affiche les détails de la personne."""
        print(f"Nom : {self.name}")
        print(f"Âge : {self.age} ans")


class Employee(Person):
    """Représente un employé (hérite de Person)."""

    def __init__(self, name, age, salary):
        """
        Initialise un employé.

        Args:
            name (str): Le nom de l'employé.
            age (int): L'âge de l'employé.
            salary (float): Le salaire de l'employé.
        """
        super().__init__(name, age)
        self.salary = salary

    def display_details(self):
        """Affiche les détails de l'employé, incluant son salaire."""
        super().display_details()
        print(f"Salaire : {self.salary}€")


# Tests
if __name__ == "__main__":
    print("=== Personne ===")
    person = Person("Alice", 30)
    person.display_details()

    print("\n=== Employé ===")
    employee = Employee("Bob", 25, 45000)
    employee.display_details()

