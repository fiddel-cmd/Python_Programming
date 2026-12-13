# Automate the cleaning name logic
messy_name = '  sARaH dAVis  '

def clean_name(messy_name):
    cleaned_name = messy_name.strip().title()
    return cleaned_name
print(clean_name(messy_name))

#Automate the assign username logic
email = 'alice.johnson@company.com'
def username(email):
    at_pos = email.find("@")
    username = email[:at_pos]
    return username
print(username(email))