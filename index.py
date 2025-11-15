import array as arr


# create an array
array_sum = arr.array('i', [1, 3, 5, 3, 7, 9 ,3])
print("Original array: "+str(array_sum))


# count number of occurences
print("Numberof occurences of the number 3 in the said array:"+str(array_sum.count(3)))


# reverse the array
array_sum.reverse()
print("Reverse the orderof the items:")
print(str(array_sum))