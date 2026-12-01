
from threading import Lock


class Registre:
    _instance = None
    _verrou = Lock()

    def __new__(cls):
        with cls._verrou:
            if cls._instance is None:
                nouvelle = super().__new__(cls)
                nouvelle._initialiser()
                cls._instance = nouvelle     # assignation APRÈS l'init complète
        return cls._instance
    
    def _initialiser(self)-> None:
        self.liste_reservations = []




    def ajouter(self, nom_client, billet)-> None:
        self.liste_reservations.append((nom_client, billet))



    def liste(self)-> list:
        return self.liste_reservations


    def total(self)-> int:
        return len(self.liste_reservations)