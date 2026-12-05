import numpy as np
from pprint import pprint 

def make_hours():
    return np.arange(0.0, 22.0, 3)
    # print(make_hours()) 


def vector_report(values):
    return { 
    "third": values[2], 
    "last": values[-1],
    "middle": values [2 : 6].tolist(), 
    "every_second": values[::2],
    "reversed": values[::-1].tolist() 
    }

vector = make_hours() 
# pprint(vector_report(vector)) 

def change_vector(values):
    val_copy = values.copy() 
    # val_copy = values
    val_copy[2 : 4] = 99
    val_copy [::2] = -1
    return val_copy

vector_new = change_vector(vector)
# print(vector)
# print(vector_new) 

def cap_above(values, limit):
    result = values.copy()
    result[result > limit] = limit
    return result 

values = np.arange(0.0, 25.0, 5.0)
limit = 12
# print(cap_above(values, limit)) 


def celsius_to_fahrenheit(values):
    result = values * 9 / 5 + 32
    return result

print(celsius_to_fahrenheit(values)) 

