from typing import List


def get_index_of_seven(nums: List[int]) -> int:
    if 7 not in nums:
        return -1
    else:
        for i, n in enumerate(nums):
            if n == 7:
                return i


def get_dist_between_sevens(nums: List[int]) -> int:
    first, second = 0, 0
    for i, n in enumerate(nums):
        if n == 7 and first == 0:
            first = i
        elif n == 7 and second < first:
            second = i
    
    return abs(first - second)


# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
