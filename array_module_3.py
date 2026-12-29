import numpy as np

#arrays using different functions in numpy library

arr_1 = np.linspace(0,10, 5)       #default behavior n = 50
print(arr_1)

arr_2 = np.logspace(1,10,10)
print(arr_2)

arr_3 = np.arange(10,20,2)
print(arr_3)

arr_4 = np.zeros(5)
print(arr_4)

arr_5 = np.ones(5)
print(arr_5)