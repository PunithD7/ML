import numpy as np
arr = np.array([1, 2, 3])
print(arr)

arr = np.array([[1, 2, 3],
             [4, 5, 6]])
print(arr)

arr = np.array((1, 3, 2))
print(arr)

import numpy as np
a = np.array([[1, 2],
           [3, 4]])

b = np.array([[4, 3],
           [2, 1]])

print ("Adding 1 to every element:", a + 1)
print ("\nSubtracting 2 from each element:", b - 2)
print ("\nSum of all array elements: ", a.sum())
print ("\nArray sum:\n", a + b)

import numpy as np
x = np.array([1, 2])
print(x.dtype)

x = np.array([1.0, 2.0])
print(x.dtype)

x = np.array([1, 2], dtype = np.int64)
print(x.dtype)

import numpy as np
arr1 = np.array([[4, 7], [2, 6]],
           dtype = np.float64)

arr2 = np.array([[3, 6], [2, 8]],
           dtype = np.float64)

Sum = np.add(arr1, arr2)
print(Sum)

Sum1 = np.sum(arr1)
print(Sum1)

Sqrt = np.sqrt(arr1)
print(Sqrt)

Trans_arr = arr1.T
print(Trans_arr)