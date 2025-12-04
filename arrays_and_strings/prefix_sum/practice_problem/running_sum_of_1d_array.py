def running_sum(nums):
    prefix = [nums[0]]

    for i in range(1, len(nums)):
        prefix.append(nums[i] + prefix[-1])

    return prefix

nums = [1,1,1,1,1]
print(f"running sum of nums {nums} is {running_sum(nums)}")