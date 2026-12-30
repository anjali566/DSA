# Find the mode of an array
# Ask whether the array has one mode or it is multimodal and accordingly proceed

def find_mode(nums):
    # Brute Force
    # max_count = float("-inf")
    # mode = None
    
    # for num in nums: # O(n)
    #     count = 0
    #     for j in nums: # O(n)
    #         if num == j:
    #             count += 1
        
    #     if max_count < count:
    #         max_count = count
    #         mode = num
    
    # return mode

    # Time Complexity-> O(n^2)
    # Space complexity-> O(1)

    # Optimal approach using a dictionary
    freq = {}

    # Dictionary creation O(n)
    # for num in nums:
    #     freq[num] = freq.get(num, 0) + 1 

    # max_freq = float("-inf")
    # mode = None
    
    # for num, frequency in freq.items():
    #     if frequency > max_freq:
    #         max_freq = frequency
    #         mode = num
    
    # return mode

    # Time complexity-> O(n)
    # Space complexity-> O(n)

#  Follow up question: What if the array is sorted?
#  or what if the array is too large?
#  or Can we do it without using the dictionary?

    index = 0
    max_count = 0
    n = len(nums)
    mode = None
    nums.sort() # Python's Timsort can require temporary memory of up to O(n) in the worst case.
    #print(nums)
    
    while index < n:
        count = 1                                                                                                                                                         
        while index + 1 < n and nums[index+1] == nums[index]:
            count += 1
            index += 1
        if count > max_count:
            max_count = count
            mode = nums[index]
        index += 1

    return mode

    # Time complexity-> O(nlogn)
    # Space complexity-> O(n)
    
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
# print(find_mode([1, 4, 4, 4, 2, 2, 8]))
# print(find_mode([1, 2, 2, 3]))
# print(find_mode([5, 5, 5, 5]))
# print(find_mode([1, 2, 3, 4]))
print(find_mode([]))
print(find_mode([5]))




    