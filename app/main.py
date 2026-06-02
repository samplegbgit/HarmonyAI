from utils.loader import load_songs
from classifier import classify_songs

songs = load_songs("../data/songs.csv")
classify_songs(songs)