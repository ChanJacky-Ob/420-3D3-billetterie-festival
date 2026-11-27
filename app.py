from flask import Flask, render_template, request
from model import Composant, Spectacle, Journee, Festival

app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.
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
s1 = Spectacle("Concert", "Scène A", "20h00", "Rock", 100, 25.00, "disponible")

s2 = Spectacle("Concert", "Scène A", "20h00", "Rock", 100, 25.00, "disponible")
print(s1==s2)
@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")
    # Construction du programme par jour (par défaut, avant la story 2)
    
    programme = {j.nom: j.spectacles for j in FESTIVAL.journees}
    return render_template("accueil.html", festival=FESTIVAL, programme=programme, tri=tri)


if __name__ == "__main__":
    app.run(debug=True)