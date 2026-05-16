def second_largest(arr1):

    if len(arr1) < 2:
        return None

    arr = list(set(arr1))   # remove duplicates

    if len(arr) < 2:
        return None

    arr.sort()

    return arr[-2]


print(second_largest([3, 1, 4, 1, 5, 9, 2, 6]))  
print(second_largest([10, 10, 10]))              
print(second_largest([5, 3]))                    
print(second_largest([-1, -2, -3]))              