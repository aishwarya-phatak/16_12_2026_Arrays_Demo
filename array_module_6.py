#multi-dimensional array
from random import random

import numpy as np
arr_1 = np.array([[11,12],[13,14]],dtype=int)

#nested for loop
for each_row in arr_1:
    for each_col in each_row:
        print(each_col)

arr_2 = np.ones((3,4))
print(arr_2)

arr_3 = np.zeros((3,4))
print(arr_3)

arr_4 = np.eye(3)
print(arr_4)

#array - single dimensional
arr_5 = np.array([1,2,3,4,5,6],dtype=int)
print(arr_5)

#reshaping of single dimensional array into multidimensional
arr_6 = np.reshape(arr_5,(2,3))
print(arr_6)

a = np.random.randint(1,10,(2,2))
print("Random function from numpy to create random number, or array")
print(a)

a1 = np.random.randint(1,10,)
print(a1)

arr_a = np.random.rand(5)
print(arr_a)

arr_b = np.random.rand(2,2)
print(arr_b)

n = np.random.random()
print(n)

arr_x = np.array([[[1,1],[2,2]],[[11,12],[13,14]]],dtype=int)
print(arr_x)

print("---------------")
print(arr_x[:,:])

print("---------------")
print(arr_x[1,1,1])