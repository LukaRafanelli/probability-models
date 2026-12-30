import random

trials = 10_000
wins = 0

for _ in range(trials):
    birthdays = [random.randint(1, 365) for _ in range (23)]
    if len(set(birthdays)) != len(birthdays):
        wins += 1

# Exact answer
no_match = 1

for i in range(23):
    no_match = no_match * (365 - i) / 365
    
print("Simulated: " , wins / trials)
print( "Exact :   ", 1 - no_match)
