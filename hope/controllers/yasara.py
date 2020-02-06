


def is_random_yasara_error(message):
    message = message.replace('\n', ' ').lower()

    if 'permissions' in message:
        return True

    elif 'connection to yasara broken' in message:
        return True

    elif 'openbabel failed' in message:
        return True
    
    elif 'povray' in message:
        return True

    return False
