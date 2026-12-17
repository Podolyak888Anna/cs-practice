import numpy as np

def make_table(rows, columns):
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix.tolist()
# print (make_table(3, 4)) 

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix.new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new.tolist()
    
def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    new_matrix = matrix.copy()
    new_matrix[row_start:row_stop, column_start:column_stop] = value
    return new_matrix 

def matrix_vector_product(matrix, vector):
    return matrix @ vector

def matrix_multiply(left, right):
    return left @ right 

