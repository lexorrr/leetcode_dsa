def maximum_average_subarray(nums, k):
    curr = 0
    for i in range(k):
        curr += nums[i]

    ans = curr / k
    for i in range(k, len(nums)):
        curr += nums[i] - nums[i - k]
        ans = max(ans, curr / k)

    return ans

nums = [1, 12, -5, -6, 50, 3]
k = 4
print(f"the subarray of {nums} with the largest average sum whose length {k} is {maximum_average_subarray(nums, k)}")