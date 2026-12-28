import array as arr
#from array import *

#arrays
arr_one = arr.array('i',[1,2,3,4,5])
print(arr_one)

for i in arr_one:
    print(i)

print("--------------")
#marks of students
marks = arr.array('i',[16,14,15])
print(marks[0])
print(marks[1])
print(marks[2])

print("--------------")
marks.append(10)
for i in marks:
    print(i)

print("--------------")
marks.insert(2, 18)

print("--------------")
for i in marks:
    print(i)
marks.remove(10)

print("--------------")
marks.extend([19,12,14])
print("--------------")
for i in marks:
    print(i)

arr_2 = arr.array('i',[11,12,13,14,15])
arr_2_copy = arr.array(arr_2.typecode,[i + 5 for i in arr_2])
print("--------------")
print(arr_2)
print(arr_2_copy)

print(arr_2[1 : 3])
print("--------------")

print(arr_2_copy[0 : 5 : 2])
print("--------neg index on arrays------")

print(arr_2_copy[-1 : -4 : -1])
print(arr_2_copy[-4 : -1])

arr_3 = arr.array('u',['A', 'B', 'C', 'D'])
arr_3_copy = arr.array(arr_3.typecode,[i for i in arr_3])

for i in arr_3:
    print(i)

for i in arr_3_copy:
    print(i)

#array module does not support array of multiple str(strings) as,
# it does not have the typecode for storing multiple strings
#only single word can be stored as Python will store this character wise.

arr_4 = arr.array('u',"Python")
print(arr_4)

for i in arr_4:
    print(i)

print("--------methods on array----------")
#methods on array

arr_7 = arr.array('i',[4,5,7,7,8,7,9,4])
print(arr_7.itemsize)

print("-------count--------")
print(arr_7.count(4))                       #count the occurrence of elements in an array
print("---------pop--------")
print(arr_7.pop())                          #only pop
print(arr_7.pop(2))                         #index based pop
print("-------extend-------")
arr_7.extend([1,2,3])                       #extend the array
for i in arr_7:
    print(i)

print("------reverse------")
arr_7.reverse()
for i in arr_7:
    print(i)
print("---------convert---------")
print(arr_7.tolist())