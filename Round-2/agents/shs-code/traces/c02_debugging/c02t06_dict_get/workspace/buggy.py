def get_age(person):
    if not person:
        return 0
    return person.get('age') or 0
