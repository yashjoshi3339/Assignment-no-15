from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
Minimum = reduce(lambda a,b: a if a<b else b,numbers)
print("Minimum: ",Minimum)