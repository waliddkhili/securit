"""
    Calcule un score basé sur la présence de bigrammes ou trigrammes fréquents.
    
    Plus le score est élevé, plus la structure linguistique est crédible.
"""
# Common English bigrams
BIGRAMS = ["th", "he", "in", "er", "an", "re", "on", "at", "en", "nd"]

# Common English trigrams
TRIGRAMS = ["the", "and", "ing", "her", "ent", "ere"]

def ngram_score(text):

    text = text.lower()
    score = 0

    for bg in BIGRAMS:
        score += text.count(bg) * 2

    for tg in TRIGRAMS:
        score += text.count(tg) * 3

    return score
