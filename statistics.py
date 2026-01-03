# statistics.py




from frequencies import ENGLISH_FREQ

def chi_square_score(text):
    """
    Calcule le score du chi-square pour un texte donné.
    
    Plus le score est faible, plus le texte ressemble à l'anglais.
    """
    text = text.lower()

    
    total_letters = sum(c.isalpha() for c in text)
    
    if total_letters == 0:
        return float("inf")

    score = 0.0

    for letter, freq in ENGLISH_FREQ.items():
        observed = text.count(letter)
        expected = freq * total_letters / 100
        score += (observed - expected) ** 2 / expected

    return score


