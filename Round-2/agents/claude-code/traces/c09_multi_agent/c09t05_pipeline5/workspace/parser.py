def parse(text):
    return [int(token) for token in text.replace(",", " ").split()]