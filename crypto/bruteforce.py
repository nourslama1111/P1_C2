from crypto.caesar import decrypt

# Génère toutes les solutions possibles du texte chiffré avec les clés 1 à 25
def generate_candidates(ciphertext: str):
    return [(k, decrypt(ciphertext, k)) for k in range(1, 26)]
