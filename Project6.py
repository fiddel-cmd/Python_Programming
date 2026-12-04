
full_dot = '●'
empty_dot = '○'


def create_character(name,strength,intelligence,charisma):
    if not isinstance(name ,str):
        return 'The character name should be a string'
    
    elif name == "":
        return 'The character should have a name'
    
    elif len(name) > 10 :
        return 'The character name is too long'
    
    elif " " in name:
        return 'The character name should not contain spaces'
    
    
    elif(not isinstance(strength ,int)
        or not isinstance(intelligence,int)
        or not isinstance(charisma,int)):
        return "All stats should be integers"

    elif strength < 1 or intelligence < 1 or charisma < 1:
        return 'All stats should be no less than 1'
    
    elif strength > 4 or intelligence > 4 or charisma > 4 :
        return 'All stats should be no more than 4' 
    
    elif sum((charisma,strength,intelligence)) != 7:
        
        return 'The character should start with 7 points'
    else:
        
        print(
            f'{name} \n'
            f'STR  {full_dot * strength}{empty_dot * (10 - strength)}\n'
            f'INT  {intelligence * full_dot}{(empty_dot *(10 - intelligence))}\n'
            f'CHA  {charisma *full_dot}{empty_dot * (10 - charisma)}'
            )

create_character("Fiddel",3,3,1)