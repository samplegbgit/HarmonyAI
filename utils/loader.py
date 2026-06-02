import csv

def load_songs(path):

    with open(path, "r") as f:
        reader = csv.reader(f)

        next(reader)

        return list(reader)