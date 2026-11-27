FESTIVAL = {
    "nom": "Festival Montréal en Fête",
    "journees": [
        {
            "nom": "Vendredi",
            "spectacles": [
                {"nom": "Les Étoiles du Nord",  "scene": "Grande Scène",   "heure": "19h00", "categorie": "pop",      "places": 5, "prix_base": 45.0, "statut": "disponible"},
                {"nom": "DJ Soleil",             "scene": "Grande Scène",   "heure": "22h00", "categorie": "électro",  "places": 5, "prix_base": 40.0, "statut": "disponible"},
                {"nom": "Trio Harmonie",         "scene": "Scène Jazz",     "heure": "18h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Samedi",
            "spectacles": [
                {"nom": "Voix du Fleuve",        "scene": "Grande Scène",   "heure": "20h00", "categorie": "folk",     "places": 5, "prix_base": 50.0, "statut": "disponible"},
                {"nom": "Quatuor Montréal",      "scene": "Scène Classique","heure": "17h00", "categorie": "classique","places": 4, "prix_base": 55.0, "statut": "disponible"},
                {"nom": "Rythmes du Monde",      "scene": "Scène Jazz",     "heure": "21h00", "categorie": "world",    "places": 3, "prix_base": 38.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Dimanche",
            "spectacles": [
                {"nom": "Grand Finale",          "scene": "Grande Scène",   "heure": "21h00", "categorie": "pop",      "places": 5, "prix_base": 60.0, "statut": "disponible"},
                {"nom": "Jazz Fusion Session",   "scene": "Scène Jazz",     "heure": "16h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
                {"nom": "Acoustic Corner",       "scene": "Scène Émergence","heure": "14h00", "categorie": "folk",     "places": 2, "prix_base": 25.0, "statut": "disponible"},
            ]
        },
    ]
}


Vendredi = Journee("Vendredi")
Vendredi.ajouter_spectacle(Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0))
Vendredi.ajouter_spectacle(Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0))
Vendredi.ajouter_spectacle(Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0))
Samedi = Journee("Samedi")
Samedi.ajouter_spectacle(Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0))
Samedi.ajouter_spectacle(Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0))
Samedi.ajouter_spectacle(Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0))
Dimanche = Journee("Dimanche")
Dimanche.ajouter_spectacle(Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0))
Dimanche.ajouter_spectacle(Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0))
Dimanche.ajouter_spectacle(Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0))

FESTIVAL = Festival("Festival de Musique")
FESTIVAL.ajouter_journee(Vendredi)
FESTIVAL.ajouter_journee(Samedi)
FESTIVAL.ajouter_journee(Dimanche)