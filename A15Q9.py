from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
product = reduce(lambda a,b: a*b,numbers)
print("produc: ",product)