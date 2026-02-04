import requests

perchance = "Daily Vibe Generator"

def get_random_words(amount=3):
    url = f"https://random-word-api.herokuapp.com/word?number={amount}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return []

words = get_random_words()

print("✨ DAILY VIBE GENERATOR ✨")
print("Perchance:", perchance)
print()

total_vowels = 0
total_letters = 0

for word in words:
    vowels = sum(1 for letter in word if letter.lower() in "aeiou")
    letters = len(word)

    total_vowels += vowels
    total_letters += letters

    print(f"• Word: {word}")
    print(f"  Letters: {letters}")
    print(f"  Vowels: {vowels}")
    print()

vibe_ratio = total_vowels / total_letters

if vibe_ratio < 0.35:
    vibe = "🌙 Mysterious"
elif vibe_ratio < 0.45:
    vibe = "✨ Calm"
else:
    vibe = "🔥 Energetic"

print("Today's vibe:", vibe)