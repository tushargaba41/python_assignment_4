import numpy as np   


one_d = np.array([10, 20, 30, 40, 50])


two_d = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])

print("----- ONE DIMENSIONAL ARRAY -----")
print("Array:", one_d)
print("Shape:", one_d.shape)       
print("Dimensions:", one_d.ndim)   
print("Data Type:", one_d.dtype)  

print("\n----- TWO DIMENSIONAL ARRAY -----")
print("Array:\n", two_d)
print("Shape:", two_d.shape)        
print("Dimensions:", two_d.ndim)    
print("Data Type:", two_d.dtype)
