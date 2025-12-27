import numpy as np
a = np.array([1,2,3])
print(a)
print(np.__version__)
print(type(a))

#### 0-D Arrays ##############
# 0- D arrays or scalars, are the elements in a array. Eacj value in an array is a 0-D arry
arr = np.array(42)
print('O - D array :', arr)
print('number of dimensions :',arr.ndim) #Check Number of Dimensions
#### 1-D Arrays ##############
# An array that has 0-D arrays as its elements is called 2-D array
arr = np.array([1,2,3])
print('1 - D array :', arr)
print('number of dimensions :',arr.ndim) # Check Number of Dimensions
#### 2-D Arrays ##############
# An array that has 1-D arrays as its elements is called uni-dimentional or 1-D array
arr = np.array([[1,2,3],[4,5,6]])
print('2 - D array :', arr)
print('number of dimensions :',arr.ndim) # Check Number of Dimensions
#### 3-D Arrays ##############
# An array that has 2- D arrays(matrices) as its elements is called 3-D.
# ... These are often used to represent a 3d order TENSOR
arr = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print('3 - D array :', arr)
print('number of dimensions :',arr.ndim) #Check Number of Dimensions
############ Higher Dimensional Arrays ########
# An array can have any number of dimensions. When the array is created, you can define the number of dimentions
# ... by using 'ndmin' argument
arr = np.array([123], ndmin = 32)
print(arr)
print('number of dimensions :', arr.ndim)

