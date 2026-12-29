def get_sort_break(nums):
    # Pseudocode and Assumptions
    # I am assuming that the aray has atleast one odd element
    # Iterate through the array 0 n-2
    # if numns[i] < nums[i+1] continue
    # else return the odd one out
    n = len(nums)
    for i in range(n-1):
        if nums[i] <= nums[i+1]:
            continue
        return nums[i+1]
    
# print(get_sort_break([2, 3, 5, 1, 9]))
# print(get_sort_break([2, 3, 5, 7, 1]))
print(get_sort_break([2, 3, 5, 7, 9]))
#If this code is inside a function and there is no other return statement, Python implicitly returns None.

# Time complexity -> O(n)
# Space complexity - > O(1)