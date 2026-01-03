from collections import Counter
from crypto.caesar import decrypt

# Fréquence des lettres en anglais (de la plus fréquente à la moins fréquente)
EN_FREQ = "etaoinshrdlcumwfgypbvkjxqz"

# Attaque par analyse fréquentielle
def frequency_attack(ciphertext: str):
    # On récupère uniquement les lettres du texte (en minuscules)
    letters = [c.lower() for c in ciphertext if c.isalpha()]
    if not letters:
        return None, None

    # Lettre la plus fréquente dans le texte chiffré
    most_common = Counter(letters).most_common(1)[0][0]

    # Calcul de la clé en supposant que la lettre la plus fréquente correspond à 'e'
    key = (ord(most_common) - ord(EN_FREQ[0])) % 26

    # Retourne la clé estimée et le texte déchiffré
    return key, decrypt(ciphertext, key)
