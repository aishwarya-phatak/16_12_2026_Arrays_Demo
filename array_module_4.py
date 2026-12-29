#array operations
import numpy as np


arr_1 = np.array([1,2,3,4,5], dtype=int)
print(arr_1 + 5)
print(arr_1 * 2)

#this is facility provided by numpy library, otherwise we iterate over by using for loop
# for i in arr_1:
#     print(i + 5)

arr_2 = np.array([11,12,13,14,15], dtype=int)
arr_3 = np.array([23,4,29,42,53], dtype=int)

print("\nSubtraction of two arrays : ", arr_2 - arr_3)

arr_5 = np.array([10,20,30,40,50],dtype=int)
print(np.sin(arr_5))
print(np.cos(arr_5))
print(np.tan(arr_5))

arr_x = np.array([11,2,10],dtype=int)
arr_y = np.array([1,2,3],dtype=int)

arr_r = (arr_x == arr_y)
print(arr_r)

print(any(arr_r))
print(all(arr_r))

print(np.logical_and(arr_x > 5, arr_y < 10))

print(np.logical_or(arr_x > 5, arr_y < 10))

print(np.logical_not(True))

print(np.logical_or(False, False))

#logical and internal working
# 11 > 5 --> True
# 2 > 5 --> False
# 10 > 5 --> True

# 1 < 10  -->True
# 2 < 10  -->True
# 3 < 10  -->True

# both point to same object of array [1,2,3]
# arr_x = arr_y   #this is not an array copy  -- array aliasing
# print(arr_x)
# print(arr_y)

#array with where statement
arr_a = np.array([1,2,3,4,5],dtype=int)
arr_result = np.where(arr_a % 2, arr_a + 10,arr_a + 5)
print(arr_result)
