import random

print("===================================")
print("🎵 MUSIC RECOMMENDATION SYSTEM 🎵")
print("===================================")

name = input("Enter your name: ")

print("\nHello", name, "😊")
print("Let's find some music for you!")


# Music recommendation dictionary
music = {
    "1": {
        "1": {
            "1": ["Ilahi", "Love You Zindagi", "Gallan Goodiyaan", "Zinda"],
            "2": ["Love Me Like You Do", "Happy", "Best Day Of My Life", "Counting Stars"],
            "3": ["3 Peg", "Lahore", "High Rated Gabru", "Born To Shine"]
        }
    },

    "2": {
        "1": {
            "1": ["Channa Mereya", "Agar Tum Saath Ho", "Phir Le Aaya Dil", "Hamari Adhuri Kahani"],
            "2": ["Someone Like You", "Let Her Go", "Lovely", "Perfect"],
            "3": ["Qismat", "Mann Bharrya", "Sakhiyaan", "Khaab"]
        }
    },

    "3": {
        "1": {
            "1": ["Apna Bana Le", "Kesariya", "Tum Se Hi", "Raabta"],
            "2": ["Perfect", "All of Me", "A Thousand Years", "Until I Found You"],
            "3": ["Khaab", "Sakhiyaan", "Do Gallan", "Joker"]
        }
    },

    "4": {
        "1": {
            "1": ["Zinda", "Malhari", "Kar Har Maidaan Fateh", "Aarambh Hai Prachand"],
            "2": ["Believer", "On Top of the World", "Thunder", "Eye of the Tiger"],
            "3": ["Born To Shine", "GOAT", "Winning Speech", "Levels"]
        }
    },

    "5": {
        "1": {
            "1": ["Iktara", "Shaam", "Kho Gaye Hum Kahan", "Aaj Jaane Ki Zid Na Karo"],
            "2": ["Photograph", "Until I Found You", "Perfect", "Let Her Go"],
            "3": ["Khaab", "So High", "Backbone", "Excuses"]
        }
    }
}


# Mood selection
while True:

    print("\nChoose your mood:")
    print("1. Happy 😊")
    print("2. Sad 😢")
    print("3. Romantic ❤️")
    print("4. Energetic ⚡")
    print("5. Relaxed 😌")

    mood = input("\nEnter the number of your mood: ")

    if mood in ["1", "2", "3", "4", "5"]:
        break
    else:
        print("\n❌ Invalid mood choice!")
        print("Please enter a number from 1 to 5.")


# Language selection
while True:

    print("\nChoose your language:")
    print("1. Hindi 🇮🇳")
    print("2. English 🇬🇧")
    print("3. Punjabi 🎵")

    language = input("\nEnter the number of your language: ")

    if language in ["1", "2", "3"]:
        break
    else:
        print("\n❌ Invalid language choice!")
        print("Please enter a number from 1 to 3.")


# Genre selection
while True:

    print("\nChoose your genre:")
    print("1. Bollywood 🎬")
    print("2. Pop 🎤")
    print("3. Lo-fi 🎧")

    genre = input("\nEnter the number of your genre: ")

    if genre in ["1", "2", "3"]:
        break
    else:
        print("\n❌ Invalid genre choice!")
        print("Please enter a number from 1 to 3.")


# Find recommendations
if mood in music and language in music[mood] and genre in music[mood][language]:

    songs = music[mood][language][genre]

    while True:

        recommended_songs = random.sample(
            songs,
            min(2, len(songs))
        )

        print("\n===================================")
        print("🎵 YOUR RECOMMENDED SONGS 🎵")
        print("===================================")

        for song in recommended_songs:
            print("🎶", song)

        print("\nWould you like another recommendation?")
        again = input("Enter yes or no: ").lower()

        if again == "yes":
            print("\n🔄 Finding another recommendation...")

        elif again == "no":
            print("\n===================================")
            print("Thank you for using Music Recommendation System! 🎵")
            print("Have a great day, " + name + "! 😊")
            print("===================================")
            break

        else:
            print("\n❌ Please enter only yes or no.")

else:
    print("\n❌ No recommendations found.")