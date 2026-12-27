from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
even_list = list(filter(lambda x: x%2==0,numbers))
print("Even: ",even_list)