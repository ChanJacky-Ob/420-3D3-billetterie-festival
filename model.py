from abc import ABC, abstractmethod


class Composant(ABC):
    def __init__(self, nom: str):
        self.nom = nom



class Spectacle(Composant):
    def __init__(self, nom, scene, heure, categorie, places, prix_base, statut="disponible"):
        super().__init__(nom)
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut

    def __repr__(self):
        return f"Spectacle: {self.nom}, Scene: {self.scene}, Heure: {self.heure}, Categorie: {self.categorie}, Places: {self.places}, Prix Base: {self.prix_base}, Statut: {self.statut}"

    def __eq__(self, other):
        if not isinstance(other, Spectacle):
            return False
        return (self.nom == other.nom and
                self.heure == other.heure )


class Journee(Composant):
    def __init__(self, nom):
        super().__init__(nom)
        self.spectacles = []

    def ajouter_spectacle(self, spectacle: Spectacle):
        self.spectacles.append(spectacle)

    def __repr__(self):
        return f"Journee: {self.nom}, Spectacles: {self.spectacles}"

    def __eq__(self, other):
        if not isinstance(other, Journee):
            return False
        return self.nom == other.nom and self.spectacles == other.spectacles


class Festival(Composant):
    def __init__(self, nom):
        super().__init__(nom)
        self.journees = []

    def ajouter_journee(self, journee: Journee):
        self.journees.append(journee)

    def __repr__(self):
        return f"Festival: {self.nom}, Journees: {self.journees}"

    def __eq__(self, other):
        if not isinstance(other, Festival):
            return False
        return self.nom == other.nom and self.journees == other.journees