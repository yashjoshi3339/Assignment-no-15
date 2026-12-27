from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
squares_list = list(map(lambda x: x**2,numbers))
print("Squares: ",squares_list)