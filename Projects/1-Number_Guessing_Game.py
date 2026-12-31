import random 

start=1;end=10;
attempts=1
# __________
random_number=random.randint(start,end)

print(f" __________ Guess a number B/W {start} To {end} __________ ")
guess=int(input(" __________ Enter Your Number __________  "))

while guess != random_number:
  if guess < random_number:
    print(" __________ Please Guess Higher Number __________")
  else:
    print(" __________ Please Guess Lower Number __________")

  guess=int(input(f" __________ Again Guess Numebr B/W {start} To {end} __________  "))
  attempts+=1

print(" __________ Congratulation You Guess the correct Number __________")
print(f" __________ Random Number is {random_number} __________")
print(f" __________ Total Attempts {attempts} __________")
