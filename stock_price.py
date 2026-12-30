import random
import math
from statistics import NormalDist   #take one tool out of the toolkit

days = 252
price = 100
years = 10_000
finals = []
r = 0.05 #interest rate on the money (ex. $1 today is worth $1.05 in a year)
T = 1 #time until expiration, in years

for _ in range (years):     # once per year
    price = 100     # reset to 100 for each year, fresh start

    for _ in range (days):        #once per day
        daily_return = random.gauss(r / days, 0.01)
        price = price * (1 + daily_return)

    finals.append(price)        # write down where we ended up

average = sum(finals) / years
total = 0

for x in finals:
    total = total + (x - average) ** 2

print ("Years recorded: ", len(finals))
print("Average: ", average)
print("Spread: ",math.sqrt( total / years))
print("Final price:", price)

strike = 100
total_payoff = 0

for x in finals:
    total_payoff = total_payoff + max(x - strike, 0)
print("Option price:" , math.exp(-r * T) * total_payoff / years)

#Black-Scholes check

S = 100 #current stock price
K = strike # strike price
sigma = 0.01 * math.sqrt(days)

N = NormalDist().cdf

d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
d2 = d1 - sigma*(math.sqrt(T))
exact = S * N(d1) - K * math.exp(-r * T) * N(d2)
print ("Black-Scholes:", exact)