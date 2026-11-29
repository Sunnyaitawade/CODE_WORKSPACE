import numpy as np
nums = np.array([10,20,30,40,50,60,70,80,90,100])
print(nums)

#directly we can apply mathematical operation
print(nums*2)

print("#" * 100)
print("Check Dimention of num py array from panda lib")
print("#" * 100)

nums2 = np.array([
    [1,2,3],
    [3,4,5]
])
print(f"Eg 1 :: {nums2}")
print(f"How many dimention for above the array:: {nums2.ndim}")
print("#" * 50)

nums3 = np.array([1,2,3,4])
print(f"Eg 2 :: {nums3}")
print(f"How many dimention for above the array::{nums3.ndim}")
print("#" * 50)

nums4 = np.array([[12,34,55,66,77],[1,2,3,4,5],[7,8,9,11,12]])
print(f"Eg 3 :: {nums4}")
print(f"How many dimention for the above array : {nums4.ndim}")

print("#" * 100)
print("Check Size of num py array from panda lib")
print("#" * 100)

print(f"Eg 1 :: {nums2}")
print(f"How much size for above the array:: {nums2.size}")
print("#" * 50)

print(f"Eg 2 :: {nums3}")
print(f"How much size for above the array:: {nums3.size}")
print("#" * 50)

print(f"Eg 3 :: {nums4}")
print(f"How much size for above the array:: {nums4.size}")


print("#" * 100)
print("Check Shape (Total no of rows and columns)of num py array from panda lib")
print("#" * 100)

print(f"Eg 1 :: {nums2}")
print(f"How shape for above the array:: {nums2.shape}")
print("#" * 50)

print(f"Eg 2 :: {nums3}")
print(f"How shape for above the array:: {nums3.shape}")
print("#" * 50)

print(f"Eg 3 :: {nums4}")
print(f"How shape for above the array:: {nums4.shape}")


print("#" * 100)
print("Check Data type of num py array from panda lib")
print("#" * 100)

print(f"Eg 1 :: {nums2}")
print(f"what Data type for above the array:: {nums2.dtype}")
print("#" * 50)

print(f"Eg 2 :: {nums3}")
print(f"what Data type for above the array:: {nums3.dtype}")
print("#" * 50)

print(f"Eg 3 :: {nums4}")
print(f"what Data type for above the array:: {nums4.dtype}")

print("#" * 100)
print("MATHEMATICAL OPERATIONS Like +, *, - of num py array from panda lib")
print("#" * 100)

num6 = np.array([10,20,30])
print(f"Array is :: : {num6}")
print(f"With addition 2 of above Array is :: : {num6+2}")
print(f"With substraction 2 from above Array is :: : {num6-2}")
print(f"With multiplication 2 from above Array is :: : {num6*2}")
print(f"With division 2 from above Array is :: : {num6/2}")

num7 = np.array([30,40,50])
print(f"Array is :: : {num7}")
print(f"With addition both above Array is :: : {num6+num7}")
print(f"With substraction both from above Array is :: : {num7-num6}")
print(f"With multiplication both from above Array is :: : {num7*num6}")
print(f"With division both from above Array is :: : {num7/num6}")

print("#" * 100)
print("STATICAL OPERATIONS Like +, *, - of num py array from panda lib")
print("#" * 100)
############NumPy Statistical Functions###############################
# NumPy provides several built-in statistical functions to perform statistical
# calculations on arrays.
# These functions are widely used in Data Science, Machine Learning and Data
# Analysis.
# Important Statistical Functions
# 1. sum() – Returns the total of all values.
# 2. mean() – Returns the average of all values.
# 3. median() – Returns the middle value after sorting the data.
# 4. min() – Returns the minimum value.
# 5. max() – Returns the maximum value.
# 6. std() – Measures how much data values are spread out from the mean(average)
print(f"Array :: {nums2}")
print(f"1) sum() :: {np.sum(nums2)}")
print(f"2) mean() :: {np.mean(nums2)}")
print(f"3) median() :: {np.median(nums2)}")
print(f"4) min() :: {np.min(nums2)}")
print(f"4) max() :: {np.max(nums2)}")
print(f"4) std() :: {np.std(nums2)}")


print("#" * 100)
print("Boolean Indexing of num py array from panda lib")
print("#" * 100)
# Boolean Indexing is used to filter NumPy array elements based on a given
# condition.
# ● It checks every element in an array against a condition.
# ● If the condition is True, the element will be selected.
# ● If the condition is False, the element will be ignored.
# ● It is very useful for filtering large datasets

print(f"Array :: {nums2}")
ar = np.array(nums2)
print(f"Array values greater tahn 2:: {ar[ar>2]}")

print("#" * 100)

marks_of_student = np.array([45,50,30,58,56,90])
print(f"marks_of_student:: {marks_of_student}")
print(f"Passed student:: {marks_of_student[marks_of_student>35]}")
print(f"Failed student:: {marks_of_student[marks_of_student<35]}")