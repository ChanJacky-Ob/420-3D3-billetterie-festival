from abc import ABC, abstractmethod

from model import Festival, Spectacle

class Tri(ABC):
    @abstractmethod
    def trier(self, spectacles: list) -> list:
        pass


class TriParJour(Tri):

    def trier(self, festival):
        programme = {}

        for journee in festival.journees:
            programme[journee.nom] = journee.spectacles

        return programme


class TriParScene(Tri):

    def trier(self, festival):
        programme = {}

        for journee in festival.journees:
            for spectacle in journee.spectacles:

                if spectacle.scene not in programme:
                    programme[spectacle.scene] = []

                programme[spectacle.scene].append(spectacle)

        return programme

class TriParCategorie(Tri):

    def trier(self, festival):
        programme = {}

        for journee in festival.journees:
            for spectacle in journee.spectacles:

                if spectacle.categorie not in programme:
                    programme[spectacle.categorie] = []

                programme[spectacle.categorie].append(spectacle)

        return programme


class ContexteAffichage:
    _strategies = {
        "jour":      TriParJour(),
        "scene":     TriParScene(),
        "categorie": TriParCategorie(),
    }

    def __init__(self, cle: str = "jour"):
        self._strategie = self._strategies.get(cle, self._strategies["jour"])

    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        return self._strategie.trier(festival)