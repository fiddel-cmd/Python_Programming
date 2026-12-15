# Automate the cleaning name logic
messy_name = '  sARaH dAVis  '

def clean_name(messy_name):
    cleaned_name = messy_name.strip().title()
    return cleaned_name
print(clean_name(messy_name))

#Automate the assign username logic
email = 'alice.johnson@company.org'
def username(email):
    if '@' not in email or '.org' and'.gmail' not in email:
        return 'Invalid email'
    
    at_pos = email.find("@")
    username = email[:at_pos]
    return username
print(username(email))

#Automate the dispay name function

def display_name(email):
    name = username(email)
    name = name.replace('.',' ').title()
    return name
print(display_name(email))

def call():
    clean_named = clean_name(messy_name)
    print(F'Cleaned name :{clean_named}')
    
    name = display_name(email)
    print(F'Displayed name:{name}')
    
    user_name = username(email)
    print(F'Username :{user_name}')
    
call()