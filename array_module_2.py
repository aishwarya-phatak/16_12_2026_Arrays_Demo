import numpy as np
from numpy import array         #use anyone for import numpy
#pip install numpy

arr_1 = array([11,22,33,44,55],dtype=int)
arr_3 = array([1,2,3,4,5],dtype=int)

arr_2 = array([10.5,67.3,89.24,52.9,41.8],dtype=float)

#inserting in an array
arr_2_insert = np.insert(arr_2,2,1000.0)
print(arr_2_insert)

#insertion of multiple values
arr_2_new = np.insert(arr_2,[1,4],[999.9,444.4])
print(arr_2_new)

#delete
arr_del = np.delete(arr_2,0)
print(arr_del)

#append
arr_append = np.append(arr_2,[78.9,55.99,100.42])
print(arr_append)

print("-----Array Addition------")
arr_add = np.add(arr_1,arr_3)
print(arr_add)

print("-----Array Subtraction------")

arr_sub = np.subtract(arr_1,arr_3)
print(arr_sub)

print("----Array Multiplication----")

arr_mul = np.multiply(arr_1,arr_3)
print(arr_mul)

print("-----Array Division------")
arr_div = np.divide(arr_1,arr_3)
print(arr_div)

#array of str data type
names = array(["Karishma","Prerana","Gayatri","Sneha","Vaishnavi"],
                 dtype=str)
print(names)

#copy array 3 to array new
arr_new = np.copy(arr_3)
print(arr_new)

arr_5 = array([10.67,2.34,90.51,100.42,11.22,42.12],
              dtype=float)
arr_5_new = np.floor(arr_5)
print(arr_5_new)

#if number of elements ain an array are odd, it will give an error
arr_split = np.split(arr_5,2)
print(arr_split)