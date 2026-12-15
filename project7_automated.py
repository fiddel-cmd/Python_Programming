# Global variables
messy_name = '  sARaH dAVis  '
email = 'company.org@'

# Automate the cleaning name logic
def clean_name(name):
    cleaned_name =  name.strip().title()
    return cleaned_name

#Automate the assign username logic
def extract_username(email):
    at_pos = email.find('@')
    if at_pos == -1 or at_pos == 0:
        return 'Invalid email'
    if at_pos == len(email)-1:
        return 'Invalid email'
    
    username = email[:at_pos]
    return username

#Automate the dispay name function

def display_name(email):
    name = extract_username(email)
    if name =="Invalid email":
        return name
    displayed_name = name.replace('.',',').title()
    return displayed_name



def call():
    cleaned = clean_name(messy_name)
    displayed = display_name(email)
    user= extract_username(email)
    
    print(F'Cleaned name: {cleaned}')
    print(F'Displayed name: {displayed}')
    print(F'Username: {user}')
        
        
    
call()