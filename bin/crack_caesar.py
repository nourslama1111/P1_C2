import argparse
from crypto.bruteforce import generate_candidates
from crypto.scoring import stopwords_score
from crypto.frequency import frequency_attack

def main():
    # Création du parseur d'arguments pour l'exécution en ligne de commande
    parser = argparse.ArgumentParser(
        description="Automatic cryptanalysis of Caesar cipher"
    )

    # Fichier contenant le message chiffré (intercepté ou fourni)
    parser.add_argument("--input", required=True, help="Path to ciphertext file")

    # Nombre de résultats les plus probables à afficher
    parser.add_argument("--top", type=int, default=5, help="Top results to display")

    args = parser.parse_args()

    # Lecture du message chiffré depuis le fichier
    with open(args.input, encoding="utf-8") as f:
        ciphertext = f.read()

    # Ensemble minimal de mots fréquents en anglais
    # Utilisé pour évaluer la qualité linguistique des textes déchiffrés
    stopwords = {"the", "and", "is", "to", "of", "in", "that", "this"}

    results = []

    # Génération de toutes les hypothèses de déchiffrement (clé 1 à 25)
    for k, text in generate_candidates(ciphertext):
        # Calcul du score linguistique basé sur la présence de mots fréquents
        score = stopwords_score(text, stopwords)

        # Stockage de la clé, du score et du texte déchiffré
        results.append((k, score, text))

    # Classement des résultats par score décroissant
    results.sort(key=lambda x: x[1], reverse=True)

    # Affichage des meilleurs résultats issus du bruteforce intelligent
    print("\n[Bruteforce + linguistic scoring]")
    for r in results[:args.top]:
        print(f"k={r[0]} score={r[1]} → {r[2]}")

    # Attaque fréquentielle (méthode statistique)
    fk, ft = frequency_attack(ciphertext)

    print("\n[Frequency attack]")
    print(f"k={fk} → {ft}")

# Point d'entrée du programme
if __name__ == "__main__":
    main()
