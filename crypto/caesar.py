# Fonction de chiffrement César

def encrypt(text: str, key: int) -> str:
    result = ""  # Texte chiffré à construire
    for c in text:
        if c.isalpha():  # On chiffre seulement les lettres
            # Détermine le code ASCII de base selon la casse ('A' ou 'a')
            base = ord('A') if c.isupper() else ord('a')
            # Décalage circulaire dans l'alphabet
            result += chr((ord(c) - base + key) % 26 + base)
        else:
            # Les caractères non alphabétiques restent inchangés
            result += c
    return result

# Fonction de déchiffrement César
def decrypt(text: str, key: int) -> str:
    # On utilise la fonction encrypt avec la clé négative pour inverser le décalage
    return encrypt(text, -key % 26)
