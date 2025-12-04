def sorted_squares(nums):
    result = []

    for num in nums:
        result.append(num * num)

    result.sort()
    return result

nums = [-4,-1,0,3,10]
print(f"nums {nums} squared is {sorted_squares(nums)}")