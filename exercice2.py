
import json
import csv
from datetime import datetime
from xml.etree.ElementTree import Element, SubElement, tostring


# Mixin 1 : Serializable
class Serializable:

    def to_json(self):
        donnees = {
            key: value
            for key, value in self.__dict__.items()
            if key != "historique"
        }
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


# Mixin 2 : Historisable
class Historisable:

    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = {
            "date": datetime.now().isoformat(),
            "description": self.description
        }
        self.historique.append(etat)


# Mixin 3 : Journalisable
class Journalisable:

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


# Mixin 4 : Horodatable
class Horodatable:

    def horodatage(self):
        return datetime.now().isoformat()


# Mixin 5 : ExportCSV
class ExportCSV:

    def exporter_csv(self, nom_fichier):
        donnees = {
            key: value
            for key, value in self.__dict__.items()
            if key != "historique"
        }

        with open(nom_fichier, "w", newline="", encoding="utf-8") as fichier:
            writer = csv.DictWriter(fichier, fieldnames=donnees.keys())
            writer.writeheader()
            writer.writerow(donnees)


# Mixin 6 : ExportXML
class ExportXML:

    def exporter_xml(self, nom_fichier):
        racine = Element(self.__class__.__name__)

        for key, value in self.__dict__.items():
            if key != "historique":
                element = SubElement(racine, key)
                element.text = str(value)

        with open(nom_fichier, "wb") as fichier:
            fichier.write(tostring(racine, encoding="utf-8"))


# Classe principale
class Contrat(
    Serializable,
    Historisable,
    Journalisable,
    Horodatable,
    ExportCSV,
    ExportXML
):

    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description
        self.date_creation = self.horodatage()

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.journaliser("Contrat modifié avec succès")


# Exemple d'utilisation
if __name__ == "__main__":

    contrat = Contrat(1, "Initial")

    print("--- Modification du contrat ---")
    contrat.modifier("Révisé")

    print("\n--- Conversion JSON ---")
    print(contrat.to_json())

    print("\n--- Historique ---")
    print(contrat.historique)

    print("\n--- Export CSV ---")
    contrat.exporter_csv("contrat.csv")
    print("Fichier contrat.csv créé.")

    print("\n--- Export XML ---")
    contrat.exporter_xml("contrat.xml")
    print("Fichier contrat.xml créé.")

    print("\n--- Création depuis JSON ---")
    nouveau_contrat = Contrat.from_json(contrat.to_json())
    print(nouveau_contrat.to_json())
