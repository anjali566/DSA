# Input -> n, [1,2,3,5]
# Output-> Find the mising number in the range 0 to n

def find_missing_number(n, nums):
    # expected_sum = (n*(n+1)) // 2
    # actual_sum = 0

    # for num in nums:
    #     actual_sum += num
    # print(actual_sum)

    # return expected_sum - actual_sum
    # Time complexity -> O(n)
    # Space complexity -> O(1)

    xor_sum = 0
    for num in nums:
        xor_sum ^= num

    for num in range(1, n+1):
        xor_sum ^= num

    return xor_sum

    # Time complexity -> O(n)
    # Space complexity -> O(1)
    
print(find_missing_number(5, [1, 2, 4, 3]))
# print(find_missing_number(6, [1, 2, 4, 5, 6]))
# print(find_missing_number(15, [10, 1, 9, 14, 4, 11, 5, 13, 12, 6, 3, 2, 7, 8]))

# Scenario: Let's suppose you are receing data packets tagged in sequence 1 to n. How you will find which datra packet is missing?
# Followup-> what if the tagging starts from 0? How will you handle this?