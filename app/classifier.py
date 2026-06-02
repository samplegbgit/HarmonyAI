def classify_songs(data):
    
    print("\n🎵 Mood Classification Report\n")

    for song, energy, dance, valence in data:

        energy = int(energy)
        dance = int(dance)
        valence = int(valence)

        if valence > 70:
            mood = "Happy"

        elif energy > 80:
            mood = "Energetic"

        elif valence < 40:
            mood = "Sad"

        else:
            mood = "Calm"

        print(f"{song} → {mood}")