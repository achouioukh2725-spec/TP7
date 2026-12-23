
from datetime import datetime
from copy import deepcopy


# Mixin 1 : ValidationMixin
class ValidationMixin:

    def valider_titre(self):
        if not self.titre or not self.titre.strip():
            raise ValueError("Le titre est obligatoire et ne peut pas être vide.")


# Mixin 2 : HistoriqueMixin
class HistoriqueMixin:

    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        ancienne_version = {
            "description": self.description,
            "date": datetime.now()
        }

        self.historique.append(deepcopy(ancienne_version))

    def afficher_historique(self):
        if not self.historique:
            print("Aucun historique disponible.")
            return

        for index, version in enumerate(self.historique, start=1):
            print(f"Version {index}:")
            print(f"Description : {version['description']}")
            print(f"Date : {version['date']}")
            print("------------------------")


# Mixin 3 : JournalisationMixin
class JournalisationMixin:

    def journaliser(self, action):
        print(f"[Journal] {datetime.now()} : {action}")


# Classe principale : Tache
class Tache(
    ValidationMixin,
    HistoriqueMixin,
    JournalisationMixin
):

    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        HistoriqueMixin.__init__(self)

        self.valider_titre()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.valider_titre()

        self.enregistrer_historique()

        self.description = description

        self.journaliser(f"Modification de la tâche '{self.titre}'")


# Exemple d'utilisation
if __name__ == "__main__":

    tache = Tache(
        "Développement Python",
        "Créer une application"
    )

    print("\n--- Première modification ---")
    tache.mettre_a_jour("Créer une application de gestion")

    print("\n--- Deuxième modification ---")
    tache.mettre_a_jour("Ajouter une interface utilisateur")

    print("\n--- Historique des modifications ---")
    tache.afficher_historique()
