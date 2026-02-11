def to_do_checker(text):
    text = text.strip()
    if text == "":
        raise Exception("There aren't any notes in here!")
    elif text.count("#TODO") != 1:
        return False
    elif text.startswith("#TODO ") or text.endswith(" #TODO"):
        return True
    return False