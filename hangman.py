import random

words = ["python", "college", "chatbot", "hangman", "friend"]
word = random.choice(words)
guessed = ["_"] * len(word)
tries = 6

print("Hangman Game! Word guess chey!")
print(" ".join(guessed))

while tries > 0 and "_" in guessed:
    letter = input("Letter type chey: ").lower()
    
    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
        print("Correct! ", " ".join(guessed))
    else:
        tries -= 1
        print(f"Wrong! {tries} tries migilai")
        print(" ".join(guessed))

if "_" not in guessed:
    print(f"Won! Word: {word}")
else:
    print(f"Lost! Word: {word}")
