score = 0
print('Guess the Animal/ Person Challenge!')
guess1 = input('Which bear lives at the North Pole? ')
answer = ('polar bear')
if guess1 == answer:
    print('Correct answer, Congratulations!')
    score = score + 1
    print('your score is', score)
else:
    print('Guess who is the dumbest peron on Earth? You!')
guess2 = input('Which bear is the cutest? ')
answer = ('tobu po')
if guess2 == answer:
    print('Correct answer, Congratulations!')
    score = score + 1
    print('your score is', score)
else:
    print('Guess who is the dumbest peron on Earth? You!')
guess3 = input('Which is the slowest animal on Earth? ')
answer = ('three-toed sloth')
if guess3 == answer:
    print('Correct answer, Congratulations!')
    score = score + 1
    print('your score is', score)
else:
    print('Guess who is the dumbest peron on Earth? You!')
print('total score = ', score)
