email = 'alice.johnson@company.com'
print(f'Email: {email}')

at_position = email.find('@')
print(f'Position of @: {at_position}')

username = email[:at_position]
print(f'Username: {username}')

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name = '  sARaH dAVis  '
print(f'Original name: {messy_name}')

clean_name = messy_name.strip().title()
print("Cleaned name: {clean_name}")

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()

print(f"Original email: '{messy_email}'")
print(f"Cleane email: '{clean_email}'")
name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f'Username: {email_user}')

#Function to replace all the messy procedural steps of cleaning an email
def make_clean_email(email):
    make_clean = email.strip().lower()
    print()
    return make_clean

# Function to automate the username creation
def user_name(email):
    new_cleaned_email = make_clean_email(email)
    check_pos = new_cleaned_email.find('@')
    return new_cleaned_email[:check_pos]
  

    
clean_email_result = make_clean_email(messy_email)
print(f"Email: {clean_email_result}")


func_user_name =  user_name(email)
print(f"User name :{func_user_name}")
