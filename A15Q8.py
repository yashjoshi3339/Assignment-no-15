from functools import reduce

numbers=[1,2,3,4,5,6,15,30]
div3_5 = list(filter(lambda x: x%3==0 and x%5==0,numbers))
print("Divisible by 3 and 5: ",div3_5)