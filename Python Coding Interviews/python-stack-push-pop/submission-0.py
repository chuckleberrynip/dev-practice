from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    result_list = []
    for x in range(len(arr)):
        result_list.append(arr.pop())
    return result_list 


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
