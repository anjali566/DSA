# Input ->arr1 = [1, 2, 3, 4, 5]
# Input ->arr2 = [6, 3, 7, 4, 1]
# Output -> intersection = [3, 4]

def array_intersection(nums1, nums2):
    # Brute force
    # I am assumming that all elements are unique
    # Iterate through array1 and check if arr 2 has that element by comparing each element of array2 with the current element
    # If yes then append into the result else skip to the next elements
    # result = []

    # for num1 in nums1: # O(n)
    #     for num2 in nums2: # O(m)
    #         if num1 == num2:
    #             result.append(num1)
    # return result

    # Time complexity -> O(N*M)
    # Space complexity -> O(N)

    # Optimise
    result = []
    st = set(nums2) # Conversion of a list into a set takes O(M) time and O(M)space 
    for num in nums1: # O(N)
        if num in st: # O(1)
            result.append(num) # O(1)

    return result
    # Time complexity -> O(N+M)
    # Space complexity -> O(N+M)
     
print(array_intersection([1, 2, 3, 4, 5], [6, 3, 7, 4, 1]))

# TODO: Explore how the code needs to be manipulated when duplicates exist. There can be two situatons. 
# Case1: We need duplicate occurences as well. Case 2: We need only one occurence for duplicates