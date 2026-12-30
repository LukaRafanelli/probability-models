import random

trials = 10_000
wins = 0

for _ in range(trials):
    birthdays = [random.randint(1, 365) for _ in range (23)]
    if len(set(birthdays)) != len(birthdays):
        wins += 1
print("Simulated: " , wins / trials)
print( "Exact :   ", 1 - (364/365) ** 23)
