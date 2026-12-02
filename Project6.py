def create_charcter(name,stats,strength,intelligence):
    if isinstance(name ,str):
        return 'The character name should be a string'
    elif name == " ":
        return 'The character should have a name'
    elif name > 10:
        return 'The character name is too  long'
    
