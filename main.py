"""
1. Secret word: the program picks a random word from a word bank and stores it in a variable.
2. The loop: runs until the player either wins or uses up all 6 guesses. A counter tracks how many guesses they've used.
3. Each guess: the player types a 5-letter word and presses Enter.
4. Feedback: under each letter, print a G (right spot), a Y (wrong spot), or a dash (not in the word).
5. Winning: if the guess equals the secret word, they win and the game ends.
6. Losing: if they hit 6 guesses without getting it, game over.
"""
import random

word_bank = ["crane", "plant", "ghost", "brick", "mouse"]
tries = 0
answer = random.choice(word_bank)


guess = None

while guess != answer and tries < 6:
    feedback = ""
    guess = input("")
    for index in range(5):
        if guess[index] == answer[index]:
            feedback += "G"
        elif guess[index] in answer:
            feedback += "Y"
        else:
            feedback += "-"
    tries += 1
    print(feedback)
if guess == answer:
    print("You win!")
else:
    print("You didn't get it in enough tries!")

    
    