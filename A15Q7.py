from functools import reduce

string=["python","AI","Machine","Code","Auto"]
length = list(filter(lambda s:len(s)>5,string))
print("length: ",length)