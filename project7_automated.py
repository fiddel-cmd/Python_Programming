# Automate the cleaning name logic
messy_name = '  sARaH dAVis  '

def clean_name(messy_name):
    cleaned_name = messy_name.strip().title()
    return cleaned_name

#Automate the assign username logic
email = 'alice.johnson@company.org'
def extract_username(email):
    if '@' not in email:
        return 'Invalid email'
    at_pos = email.find("@")
    username = email[:at_pos]
    return username

#Automate the dispay name function

def display_name(email):
    extracted_name = extract_username(email)
    extracted_name = extracted_name.replace('.',' ').title()
    return extracted_name


def call():
    cleaned = clean_name(messy_name)
    displayed = display_name(email)
    user= extract_username(email)
    
    print(F'Cleaned name: {cleaned}')
    print(F'Displayed name: {displayed}')
    print(F'Username: {user}')
        
        
    
call()