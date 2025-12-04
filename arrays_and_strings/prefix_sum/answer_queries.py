def answer_queries(nums, queries, limit):
    prefix = [nums[0]]

    for i in range(1, len(nums)):
        print(f"nums[i]: {nums[i]}, prefix[-1]: {prefix[-1]}")
        prefix.append(nums[i] + prefix[-1])

    print(f"prefix: {prefix}")

    ans = []
    for x, y in queries:
        print(f"x, y : {x}, {y}")
        print(f"curr = {prefix[y]} - {prefix[x]} + {nums[x]}")
        curr = prefix[y] - prefix[x] + nums[x]
        ans.append(curr < limit)

    return ans

nums = [1, 6, 3, 2, 7, 2]
queries = [[0, 3], [2, 5], [2, 4]]
limit = 13
print(f"nums {nums} with queries {queries} and limit {limit} : {answer_queries(nums, queries, limit)}")