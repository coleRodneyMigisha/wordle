import random

four = ['four', 'word', 'fire', 'road', 'wash', 'love', 'team', 'code', 'wire', 'rain']
five = ['bread', 'fifth', 'again', 'apple', 'chore', 'fixed', 'kudos', 'space', 'chose', 'power']
six = ['intern', 'praise', 'python', 'friend', 'charge', 'bought', 'silent', 'xiaomi', 'hotdog', 'online']

print('-----WORDLE!-----')

print(' ')
wordLength = input('Choose 4, 5, or 6? ')
print(f"You're guessing a {wordLength} letter word")

print(' ')
if wordLength == '4':
    word = random.choice(four)
elif wordLength == '5':
    word = random.choice(five)
elif wordLength == '6':
    word = random.choice(six)
guesses = int(wordLength) + 1
while guesses > 0:
    print(" ")
    guess = input('enter guess: ')
    
    if len(guess) > len(word) or len(guess) < len(word):
        print('wrong length... try again')
    else:
        outputGuess = []
        for index in range(len(guess)):
            if guess[index] == word[index]:
                outputGuess.append(guess[index].upper())
            elif guess[index] != word[index] and guess[index] in word:
                outputGuess.append(guess[index])
            else:
                outputGuess.append('*')
        toShow = ''
        for i in outputGuess:
            toShow += i
        print(toShow)
        print('''
            CAPITAL -> right letter, right position
            small -> right letter, wrong position
            * -> wrong letter, not in the word
        ''')
        if toShow.lower() == word:
            guesses = 0
    if guesses > 0:
        guesses -= 1

if toShow.lower() == word:
    print('You got it right!')
else:
    print(f'''
        Tough!
          All out of guesses, the right word was '{word}'.
          Better luck next time.
''')