"""
breaker.py
----------
Implements the smart Caesar cipher breaker using:
- Chi-Square
- N-grams
"""

from caesar import caesar_decrypt
from statistics import chi_square_score
from ngrams import ngram_score


def smart_break(ciphertext):
    """
    Automatically breaks a Caesar cipher without knowing the key.

    :param ciphertext: encrypted text
    :return: (best_shift, decrypted_text)
    """
    best_score = float("inf")
    best_shift = 0
    best_text = ""

    for shift in range(26):
        decrypted = caesar_decrypt(ciphertext, shift)

        # Base statistical score (lower is better)
        score = chi_square_score(decrypted)

        # Improve score using n-grams
        score -= ngram_score(decrypted)

        if score < best_score:
            best_score = score
            best_shift = shift
            best_text = decrypted

    return best_shift, best_text
