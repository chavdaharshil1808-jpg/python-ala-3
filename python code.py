import math

p = 1000
r = 5
t = 2

ci = p * math.pow((1 + r/100), t) - p

print("Compound Interest = {:.2f}".format(ci))