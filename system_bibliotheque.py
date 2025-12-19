from datetime import datetime

class Document:
    """
    Classe de base pour tous les documents.
    Définit les attributs et l'interface communs.
    """
    def __init__(self, titre: str, annee: int):
        self._titre = titre
        self._annee = annee 

    @property
    def titre(self) -> str:
        return self._titre
    
    @property
    def annee(self) -> int:
        return self._annee

    def afficher(self):
        """Méthode de base qui sera surchargée."""
        print(f"Document: {self.titre} ({self.annee})")
        
    def est_recent(self, annee_actuelle=datetime.now().year) -> bool:
        """Méthode utilitaire: Vrai si publié il y a 5 ans ou moins."""
        return (annee_actuelle - self.annee) <= 5


class Livre(Document):
    """Classe dérivée: spécialisation pour les livres."""
    def __init__(self, titre: str, annee: int, auteur: str):
        # Appel du constructeur parent
        super().__init__(titre, annee)
        self._auteur = auteur

    def afficher(self):
        """Surcharge: Affichage personnalisé pour un Livre."""
        # Utilise self.est_recent() (héritage)
        print(f"Livre: {self.titre} par {self._auteur} ({self.annee}). Récent: {self.est_recent()}")


class Magazine(Document):
    """Classe dérivée: spécialisation pour les magazines."""
    def __init__(self, titre: str, annee: int, numero: int):
        # Appel du constructeur parent
        super().__init__(titre, annee)
        self._numero = numero

    def afficher(self):
        """Surcharge: Affichage personnalisé pour un Magazine."""
        print(f"Magazine: {self.titre} No. {self._numero} ({self.annee}). Récent: {self.est_recent()}")


class Bibliotheque:
    """
    Classe conteneur utilisant la Composition pour gérer une collection de Documents.
    """
    def __init__(self):
        self.collection: list[Document] = []

    def ajouter_document(self, doc: Document):
        """Ajoute un document à la collection."""
        self.collection.append(doc)

    def afficher_collection(self):
        """Affiche tous les documents en utilisant le Polymorphisme."""
        print("\n--- COLLECTION DE LA BIBLIOTHÈQUE ---")
        for doc in self.collection:
            doc.afficher()

    def rechercher(self, titre: str) -> list[Document]:
        """Recherche de documents par titre (simple sous-chaîne)."""
        resultats = []
        titre_lower = titre.lower()
        for doc in self.collection:
            if titre_lower in doc.titre.lower():
                resultats.append(doc)
        return resultats


# --- TEST PRINCIPAL ET DÉMONSTRATION ---

if __name__ == '__main__':
    
    ma_bibliotheque = Bibliotheque()
    
    # Ajout d'instances
    ma_bibliotheque.ajouter_document(Livre("1984", 1949, "George Orwell"))
    ma_bibliotheque.ajouter_document(Magazine("Science & Vie", 2024, 456)) 
    ma_bibliotheque.ajouter_document(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))
    ma_bibliotheque.ajouter_document(Magazine("Nature", 2023, 1)) 
    
    ma_bibliotheque.afficher_collection()
    
    # Test de la fonction de recherche
    print("\n--- Résultat de la recherche pour 'Science' ---")
    resultats = ma_bibliotheque.rechercher("Science")
    if resultats:
        resultats[0].afficher()
    else:
        print("Aucun résultat trouvé.")

# Sortie obtenue:
#--- COLLECTION DE LA BIBLIOTHÈQUE ---
#Livre: 1984 par George Orwell (1949). Récent: False
#Magazine: Science & Vie No. 456 (2024). Récent: True
#Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943). Récent: False
#Magazine: Nature No. 1 (2023). Récent: True

#--- Résultat de la recherche pour 'Science' ---
#Magazine: Science & Vie No. 456 (2024). Récent: True