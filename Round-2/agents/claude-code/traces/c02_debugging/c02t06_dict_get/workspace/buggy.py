def get_age(person):
    if not person:
        return 0
    age = person.get('age')
    return 0 if age is None else age
