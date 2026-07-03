import random
words = [
    ("banana", "Fruit"),
    ("orange", "Fruit"),
    ("mango", "Fruit"),
    ("grapes", "Fruit"),
    ("papaya", "Fruit"),
    ("apple", "Fruit"),
    ("carrot", "Vegetable"),
    ("potato", "Vegetable"),
    ("tomato", "Vegetable"),
    ("onion", "Vegetable"),
    ("cabbage", "Vegetable"),
    ("tiger", "Animal"),
    ("elephant", "Animal"),
    ("rabbit", "Animal"),
    ("monkey", "Animal"),
    ("zebra", "Animal"),
    ("homee", "Name"),
    ("anjali", "Name"),
    ("vyshnavi", "Name"),
    ("radhika", "Name"),
    ("sathish", "Name"),
    ("india", "Country"),
    ("canada", "Country"),
    ("japan", "Country"),
    ("brazil", "Country"),
    ("china", "Country")
]
word, category = random.choice(words)
guessed = []
attempts = 6
print("Welcome to Hangman Game")
print("Category:", category)
while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)
    if "_" not in display:
        print("Congratulations! You guessed the word.")
        break
    print("Attempts Left:", attempts)
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter.")
        continue
    if guess in guessed:
        print("You already guessed that letter.")
        continue
    guessed.append(guess)
    if guess in word:
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong Guess!")
if attempts == 0:
    print("\nGame Over!")
    print("The word was:", word)