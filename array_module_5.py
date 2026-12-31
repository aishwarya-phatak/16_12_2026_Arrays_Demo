# both point to same object of array [1,2,3]
import numpy as np

arr_x = np.array([1,2,3],dtype=int)
arr_y = np.array([4,5,6],dtype=int)
print(arr_x)
print(arr_y)
arr_y = arr_x   #this is not an array copy  -- array aliasing
print("-------------")
print(arr_x)
print(arr_y)

#view in array

arr_1 = np.array([1,2,3],dtype=int)
arr_2 = arr_1.view()

print("arr 2 ",arr_2)
print("arr 1", arr_1)

arr_2[1] = 21

print("arr_1[1]",arr_1[1])
print("arr_2[1]",arr_2[1])


#array copy
print("-----------------")
arr_3 = np.array([11,12,13],dtype=int)
arr_4 = arr_3.copy()

arr_3[0] = 100
print("arr_3[0]",arr_3[0])
print("arr_3[1]",arr_3[1])
print("----------------")
arr_5 = np.array([25,35,45,55,65,75,85,95,105],dtype=int)
print(arr_5[:])
print(arr_5[::])
print(arr_5[3:7])
print(arr_5[::2])
print(arr_5[-4: -1])
print(arr_5[-1:-5:-1])

arr_6 = np.array([[1,1],[34,34]],dtype=int)
print(arr_6.ndim)
print(arr_6.shape)
print(arr_5.ndim)
print(arr_5.shape)

arr_7 = np.array([[1,1],[34,34],[56,21]],dtype=int)
print("Shape is : ",arr_7.shape)

#size --> gives total number of array elements
print("Size of array is :",arr_7.size)

#itemsize --> gives array size in bytes
print("item size is : ",arr_7.itemsize)

print("dtype is : ",arr_7.dtype)

print("n bytes is : no. of elements * size of each element : ",arr_7.nbytes)

arr_8 = np.array([10,11,12,13,14,15],dtype=int)
print("Shape is : ",arr_8.shape)
print(np.reshape(arr_8,(3,2)))
print(np.reshape(arr_8,(2,3)))


arr_10 = np.array([[[1,3],[2,2]],[[90,90],[20,20]]],dtype=int)
print("Shape is : ",arr_10.shape)

# indices represents frame, row, col
print(arr_10[0,0,1])
print(arr_10[1,1,1])

arr_i = np.array([[1,2,3,4,5],[4,5,6,7,8]])
print(arr_i[0:1])         #this will give 1st row that is 0th row

print(arr_i[0:2])         #this will give 0th and 1st both the rows

print(arr_i[0:2,1:2])

