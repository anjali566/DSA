# Input -> [4, 1, 6, 7, 1, 6, 7]
# Output -> 4

def find_unique_element(nums):
    # freq = {}

    # for num in nums: # O(n)
    #     freq[num] = freq.get(num, 0) + 1

    # for num, frequency in freq.items(): # O(n)
    #     if frequency == 1:
    #         return num
    
    # return -1

# Time Complexity-> O(n)
# Space Complexity-> O(n)

# Optimal
# We will try to use the XOR bit wise operator
# A^A=0 | A^0=A | (A^B)^C=A^(B^C) | A^B=B^A
    xor_sum = 0 # Unique_element
    for num in nums:
        xor_sum ^= num

    return xor_sum

# Time Complexity -> O(n)
# Space Complexity -> O(1)

print(find_unique_element([4, 1, 6, 7, 1, 6, 7]))