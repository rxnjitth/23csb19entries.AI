#Sum pairs 

def s_pairs(arr, target):

    seen = set()

    for num in arr:
        c = target - num   #subracting the element from target 

        if c in seen:
            return list([c, num])
        seen.add(num)
    return list()


print(s_pairs([1,2,3,4,5],5))

print(s_pairs([2,7,11,15],9))

print(s_pairs([3,3,3],6))

print(s_pairs([1,2,3],10))
