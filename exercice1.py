
from datetime import datetime
from abc import ABC, abstractmethod
import json


# Mixin 1 : Horodatable
class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


# Mixin 2 : Validable
class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")


# Mixin 3 : Serializable
class Serializable:
    def to_json(self):
        donnees = {
            "titre": self.titre,
            "contenu": self.contenu
        }
        return json.dumps(donnees, ensure_ascii=False, indent=4)


# Mixin 4 : Historisable
class Historisable:
    def __init__(self):
        self.historique = ["Document créé"]

    def ajouter_action(self, action):
        self.historique.append(action)

    def afficher_historique(self):
        for action in self.historique:
            print(action)


# Classe abstraite
class DocumentBase(ABC):

    @abstractmethod
    def sauvegarder(self):
        pass


# Classe principale
class Document(
    Horodatable,
    Validable,
    Serializable,
    Historisable,
    DocumentBase
):

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu
        Historisable.__init__(self)

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.ajouter_action("Document sauvegardé")
        print(f"Document '{self.titre}' sauvegardé.")


# Exemple d'utilisation
doc = Document("Rapport", "Contenu important")

print("--- Sauvegarde ---")
doc.sauvegarder()

print("\n--- Conversion JSON ---")
print(doc.to_json())

print("\n--- Historique ---")
doc.afficher_historique()
