import time
import sys

def print_lyrics():
    lyrics = [
        "teri aankhon mein tareefon ki talash hai..",
        "meri mehfil tere jaane se veeran hai..",
        "mai bas shayar bana hoon ..",
        "sirf tu sunne........",
        "Haaye"
    ]

    delays = [1.0, 0.1, 1.12, 0.9, 0.8]

    print("Arz kya hai?........:\n")
    time.sleep(1.4)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delays[i])

print_lyrics()