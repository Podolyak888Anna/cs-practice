# # import numpy as np

# # def reshape_rows (values, width):
# #     values = np.asarray(values, dtype = float)
# #     padding = width - (values.size % width) 
# #     if padding < width:
# #         values = np.append(values, [0.0] * padding)
# #     values = values.reshape(-1, width)
# #     return values

# # values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] 
# # print(reshape_rows(values, 3)) 



# import numpy as np

# def block (matrix, rows, columns):
#      matrix = np.asarray(matrix, dtype = float) 
#      res = matrix[np.ix_ (rows, columns)] 
#      return res

# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# rows = [0, 2]
# columns = [1, 2]
# print(block(matrix, rows, columns)) 


import numpy as np

def column_means(matrix):
    matrix = np.asarray(matrix, dtype = float) 
    return np.mean(matrix, axis = 1) 


matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(column_means(matrix)) 
