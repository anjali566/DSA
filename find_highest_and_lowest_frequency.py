# Input-> [2, 5, 1, 1, 7, 7, 7]
# Highest-> 7
# lowest-> 2
# I am assuming that the array has only one highest and lowest frequency element respectively

def find_highest_and_lowest_frequency_element(nums):
    # BruteForce
    # maxi = float("-inf")
    # mini = float("inf")
    # max_element = None
    # min_element = None

    # for num in nums: # O(n)
    #     count = 0
    #     for j in nums: # O(n)
    #         if num == j:
    #             count += 1
    #     if maxi < count:
    #         maxi = count
    #         max_element = num
    #     if mini > count:
    #         mini = count
    #         min_element = num

    # return max_element, min_element

    # Time complexity-> O(n^2)
    # Space complexity-> O(1)

    # Optimised using dictionary
    freq = {}
    for num in nums: # O(n)
        freq[num] = freq.get(num, 0) + 1 # O(1) O(1)

    maxi = float("-inf")
    mini = float("inf")
    max_element = None
    min_element = None

    for num, frequency in freq.items(): # O(n)
        if frequency > maxi:
            maxi = frequency
            max_element = num
        if frequency < mini:
            mini = frequency
            min_element = num

    return max_element, min_element
    
    # Time complexity-> O(n)
    # Space complexity-> O(n)

# print(find_highest_and_lowest_frequency_element([2, 1, 1, 7, 7, 7]))
print(find_highest_and_lowest_frequency_element([7, 7, 7]))