def max_element(nums):
# I am assuming that the array has atleast one element
# Give a default value to max
# iterate through the array from 0 to n-1
# Compare eahc array elemnt with the max
# if an array element is greater than the default value then the max value is the new array element
    maxi = float("-inf")
    
    for num in nums:
        if num > maxi:
            maxi = num
    return maxi

print(max_element([2, 3, 6, 1, 8]))
print(max([2, 3, 6, 1, 8]))
 # Time complexity-> O(n)
 # Space comnplexity -> O(1)


