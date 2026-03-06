def get_data(path):
    with open(path, "rb") as f: #transformam totul direct in binary, txt sau binary indiferent ce ar fi si doar citim asa
        return f.read()

