import string

# Calcule un score basé sur le nombre de mots vides (stopwords) présents dans le texte
def stopwords_score(text: str, stopwords: set) -> int:
    score = 0
    for word in text.split():
        # Nettoie le mot des ponctuations et passe en minuscules
        w = word.strip(string.punctuation).lower()
        # Incrémente le score si le mot est un stopword
        if w in stopwords:
            score += 1
    return score
