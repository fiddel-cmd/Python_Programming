def caesar(text, shift):
    if not isinstance(shift ,int) or isinstance(shift,bool) :
        return 'shift must be an integer value'
    elif shift < 1:
        return 'Shift must be a positive value.'
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', -1)
print(encrypted_text)