def check_for_target(nums, target):
    left, right = 0, len(nums) - 1

    while left < right:
        curr = nums[left] + nums[right]
        if curr == target:
            return True

        if curr > target:
            right -= 1
        else:
            left += 1

    return False

nums_sample = [1, 2, 4, 6, 8, 9, 14, 15]
target_sample = 1
print(f"is the sum of two numbers in the nums equal to the target? {check_for_target(nums_sample, target_sample)}")