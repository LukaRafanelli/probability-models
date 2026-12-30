import random

trials = 100_000
wins = 0

for _ in range(trials):
    rolls = [random.randint(1, 6) for _ in range (4)]
    if 6 in rolls:
        wins += 1

print("Simulated:", wins / trials)
print("Exact:     ", 1 - (5 / 6) ** 4)


