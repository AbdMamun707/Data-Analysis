# # import numpy as np
# #
# # arr = np.array([1,2,3,4,5])
# # print(arr)       # array এর মান প্রিন্ট করবে
# # print(arr.dtype)
#
# # import numpy as np
# # arr = np.array((1,2,3,4,5))
# # print(arr)
#
#
# # import numpy as np
# #
# # a = np.array(42)
# #
# # b = np.array([1, 2, 3, 4, 5])
# #
# # c = np.array([
# #               [1, 2, 3],
# #               [4, 5, 6]
# #               ]
# #              )
# #
# # d = np.array([
# #                [
# #                [1, 2, 3],
# #                [4, 5, 6]
# #                ],
# #               [
# #                [1, 2, 3],
# #                [4, 5, 6]
# #               ]
# #                 ])
# # # e = np.array([]
# #
# # print(a.ndim)
# # print(b.ndim)
# # print(c.ndim)
# # print(d.ndim)
# # import numpy as np
# # f = np.array([ [[1,2,3,4],[4,5,6,5]], [[7,8,9,5],[10,11,12,5]],[[5,1,2,3]] ])   # ndim = 3
# # print(f)
# # import numpy as np
# #
# # arr = np.array([1, 2, 3, 4], ndmin=4)
# #
# # print(arr)
# # print('number of dimensions :', arr.ndim)
# import numpy as np
#
# a = [[1,2,3,4,5],[5,6,7,8,9]]
# arr = np.array(a)
# print(arr)
# print(arr.shape)
# print(len(arr))
# print(np.size(arr))
# print(type(arr))
# print(arr.dtype)
# print(arr.astype(float))
# print(arr.astype(int))
# print(arr.astype(str))
import numpy
import numpy as np

# function on array
# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
# arr2 = np.array([1,2,3,4,5])
# print(arr1+arr2)

# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
# arr2 = np.array([1,2,3,4,5])
# print(arr1-arr2)
# print(np.subtract(arr1,arr2))

# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
# arr2 = np.array([1,2,3,4,5])
# print(arr1/arr2)
# print(np.divide(arr1,arr2))

# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
# arr2 = np.array([1,2,3,4,5])
# print(arr1*arr2)
# print(np.multiply(arr1,arr2))

# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
# arr2 = np.array([5])
#
# print(np.pow(arr1,arr2))

# import numpy as np
#
# arr1 = np.array([1,2,3,4,5])
#
# print(np.sqrt(arr1))
# print(arr1.astype(int))

#concatanate

#
# import numpy as np
#
# arr1 = np.array([[1,2],[3,4]])
# arr2 = np.array([[1,7],[8,9]])
# concatenated = np.concatenate([arr1, arr2], axis=0)
# result = np.unique(concatenated, axis=0)
#
# print(result)

#
# import numpy as np
#
# arr1 = np.array([[1,2],[3,4]])
# arr2 = np.array([[1,7],[8,9]])
# concatenated = np.concatenate([arr1, arr2], axis=0)
# result = np.unique(concatenated, axis=0)
#
# print(np.hstack((arr1, arr2)), np.hstack((arr1, arr))) /horizontal
# print(np.vstack((arr1, arr2)), np.vstack((arr1, arr2))) /vertical

# split arry
# a = np.array([1,2,3,4,5])
# b = np.array_split(a,3)
# print(b)

# a = np.array([1,2,3,4,5])
# b = np.array_split(a,3)
# print(b[1])

#append

# import numpy as np
# a = np.array([1,2,3,4,5])
# print(np.append(a,6))

#insert

# import numpy as np
# a = np.array([1,2,3,4,5])
# print(np.insert(a,1,5))

#delete

# import numpy as np
# a = np.array([1,2,3,4,5])
# print(np.delete(a,1))


# sort,filter,search

# import numpy as np
# ar = np.array([[1,2,3],[4,5,6]])
# print(np.sort(ar))
# print(np.where(ar))

# aggregating function
#
# import numpy as np
# from numpy.ma.core import cumsum
#
# a = np.array([1,2,3,4,5])
#
# print(np.sum(a))
# print(np.max(a))
# print(np.min(a))
# print(np.mean(a))
#
# print(cumsum(a))


# statistic function

# import numpy as np
# import statistics as stats
# baked_food = [200,300,150,130,200,280,170,188]
#
# a = np.array(baked_food)
# print(np.mean(baked_food))   #sum of all values/num of values
# print(np.median(baked_food))
# print(stats.mode(baked_food))
# print(np.std(baked_food))
# print(np.var(baked_food))
# print(np.max(baked_food))
# print(np.min(baked_food))

# correlation
tobacco_consumption = [30,50,10,30,50,40]
deaths = [100,120,70,100,120,112]
print(np.corrcoef([tobacco_consumption,deaths]))






