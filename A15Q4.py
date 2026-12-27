from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
Addition = reduce(lambda a,b: a+b,numbers)
print("Addition: ",Addition)