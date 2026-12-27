from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
odd_list = list(filter(lambda x: x%2!=0,numbers))
print("Odd: ",odd_list)