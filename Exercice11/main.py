class BankAccount:
    """Représente un compte bancaire avec des opérations de base."""
    
    def __init__(self, account_holder, balance=0.0):
        """
        Initialise un compte bancaire.
        
        Args:
            account_holder (str): Le nom du titulaire du compte.
            balance (float): Le solde initial du compte (par défaut 0.0).
        """
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        """
        Dépose de l'argent sur le compte.
        
        Args:
            amount (float): Le montant à déposer.
        """
        if amount > 0:
            self.balance += amount
            print(f"Dépôt de {amount}€ effectué avec succès.")
        else:
            print("Erreur : Le montant doit être positif.")
    
    def withdraw(self, amount):
        """
        Retire de l'argent du compte.
        
        Args:
            amount (float): Le montant à retirer.
        """
        if amount <= 0:
            print("Erreur : Le montant doit être positif.")
        elif amount > self.balance:
            print("Erreur : Solde insuffisant.")
        else:
            self.balance -= amount
            print(f"Retrait de {amount}€ effectué avec succès.")
    
    def display_balance(self):
        """Affiche le solde et le nom du titulaire du compte."""
        print(f"Titulaire : {self.account_holder}")
        print(f"Solde : {self.balance}€")


# Exemple d'utilisation
account = BankAccount("Antoine Dupont", 1000.0)
account.display_balance()
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)  # Tentative de retrait supérieur au solde
account.display_balance()
