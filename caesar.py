
# caesar.py
# Implémentation du chiffrement et du déchiffrement de César

def caesar_encrypt(text, shift):
    result = "" 
   

    for c in text:
        
        if c.isupper():
            result += chr((ord(c) - 65 + shift) % 26 + 65)

       
        elif c.islower():
            result += chr((ord(c) - 97 + shift) % 26 + 97)

        else:
            result += c

    return result


def caesar_decrypt(text, shift):
    """
    Déchiffre un texte chiffré par César avec un décalage donné.
    
    Hypothèse : le texte original est en anglais et utilise l'alphabet latin.
    """
    return caesar_encrypt(text, -shift)
