def caesar(text, shift, encrypt = True):
    if not isinstance(shift ,int) or isinstance(shift,bool) :
        return 'shift must be an integer value'
    elif shift < 1 or shift > 25:
        return 'Shift must be a integer between 1 and 25.'
    elif encrypt is not  True :
        shift = - shift
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)


def encrypt(text ,shift):
    return caesar(text ,shift)
    
def decrypt(text  , shift):
    return caesar(text , shift , False)

encrypted_text = encrypt('freeCodeCamp', 6 )
print(encrypted_text)

encrypted_text_2 = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
decrypt_text = decrypt(encrypted_text_2,13)
encripted_text_3 = "lxkkIujkIgsv"
decrypt_text1 = decrypt(encripted_text_3,6)
print(decrypt_text)
print(decrypt_text1)

