# Automate the cleaning name logic
messy_name = '  sARaH dAVis  '

def clean_name(messy_name):
    cleaned_name = messy_name.strip().title()
    return cleaned_name

print(clean_name(messy_name))