class Employe:
    """
    Classe de base pour tous les employés.
    Définit les attributs et le comportement commun par défaut.
    """
    def __init__(self, nom: str, salaire_base: float):
        # Utilisation d'attributs publics pour la simplicité ici,
        # mais on utiliserait self._nom et self._salaire_base pour une meilleure encapsulation.
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self) -> float:
        """
        Calcule le salaire total. Dans la classe de base, c'est le salaire de base.
        Sera surchargé par les classes enfants.
        """
        return self.salaire_base

    def __str__(self) -> str:
        """
        Représentation textuelle de l'employé.
        NOTE: Cette méthode utilise le polymorphisme en appelant self.salaire_total().
        """
        return f"{self.nom} gagne {self.salaire_total():.2f} €"

# --- CLASSE DÉRIVÉE 1 : MANAGER ---

class Manager(Employe):
    """
    Classe spécialisée pour les managers, ajoutant une prime.
    """
    def __init__(self, nom: str, salaire_base: float, prime: float):
        # Appel du constructeur parent pour initialiser nom et salaire_base
        super().__init__(nom, salaire_base) 
        self.prime = prime

    def salaire_total(self) -> float:
        """
        Surcharge de la méthode : Salaire de base + Prime.
        """
        return self.salaire_base + self.prime

# --- CLASSE DÉRIVÉE 2 : DEVELOPPEUR ---

class Developpeur(Employe):
    """
    Classe spécialisée pour les développeurs, ajoutant une technologie et un bonus.
    """
    def __init__(self, nom: str, salaire_base: float, technologie: str):
        # Appel du constructeur parent
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self) -> float:
        """
        Surcharge de la méthode : Salaire de base + Bonus spécifique à la technologie.
        """
        # Logique métier spécifique au développeur
        if self.technologie.lower() == 'python':
            bonus = 500.0
        else:
            bonus = 300.0
            
        return self.salaire_base + bonus

# --- EXÉCUTION DE TEST ET DÉMONSTRATION DU POLYMORPHISME ---

if __name__ == '__main__':
    
    print("=== Création des Instances ===")
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")
    d2 = Developpeur("Diana", 2200, "Java")
    
    print("\n=== Démonstration du Polymorphisme (Boucle Unique) ===")
    
    # La liste contient des objets de types différents, mais le "print(personne)" 
    # appelle la méthode salaire_total() appropriée pour CHAQUE type.
    for personne in [e, m, d, d2]:
        print(f"Type: {type(personne).__name__:<12} | {personne}")

    print("\n=== Vérification des Calculs ===")
    print(f"Salaire d'Alice (Employe) : {e.salaire_total():.2f} € (2000)")
    print(f"Salaire de Bob (Manager)  : {m.salaire_total():.2f} € (2500 + 800)")
    print(f"Salaire de Charlie (Python) : {d.salaire_total():.2f} € (2200 + 500)")
    print(f"Salaire de Diana (Java)   : {d2.salaire_total():.2f} € (2200 + 300)")

# Sortie Attendue:
# Alice gagne 2000.00 €
# Bob gagne 3300.00 €
# Charlie gagne 2700.00 €
# Diana gagne 2500.00 €