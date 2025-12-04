def find_best_subarray(nums, k):
    curr = 0
    for i in range(k):
        curr += nums[i]

    ans = curr
    print(f"ans: {ans}")
    for i in range(k, len(nums)):
        # remove left and add right element
        curr += nums[i] - nums[i - k]
        print(f"{curr} += {nums[i]} - {nums[i - k]} = {curr}")
        ans = max(ans, curr)

    return ans

nums = [3, -1, 4, 12, -8, 5, 6]
k = 4
print(f"the sum of the subarray of {nums} with the largest sum whose length {k} is {find_best_subarray(nums, k)}")