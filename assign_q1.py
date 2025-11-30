import numpy as np

list1 = [1, 2, 3, 4]

arr1 = np.array([1, 2, 3, 4])

print("Python List:", list1)
print("NumPy Array:", arr1)

print("\nList Operation (each element doubled):")
print([x * 2 for x in list1])   

print("\nArray Operation (vectorized):")
print(arr1 * 2) 

print("\nData type of list element:", type(list1[0]))
print("Data type of NumPy array element:", arr1.dtype)

print("\nMemory used by list:", list1.__sizeof__(), "bytes")
print("Memory used by array:", arr1.nbytes, "bytes")
