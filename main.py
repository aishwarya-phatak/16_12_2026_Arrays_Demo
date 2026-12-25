import array as arr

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
print("--------------")