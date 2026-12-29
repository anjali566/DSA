def get_average(nums):
    total_sum = 0
    
    for num in nums:
        total_sum += num
    return total_sum / len(nums)

print(get_average([2, 5, 1, 6, 4]))

# Time complexity - > O(n)
# Space complexity -> O(1)