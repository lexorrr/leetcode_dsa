# You are given a binary string s (a string containing only "0" and "1").
# You may choose up to one "0" and flip it to a "1".
# What is the length of the longest substring achievable that contains only "1"?

# what is the longest substring that contains at most one "0"
def find_length(s):
    # curr is the current number of zeros in the window
    left = curr = ans = 0
    for right in range(len(s)):
        if s[right] == "0":
            curr += 1
        while curr > 1: # because curr will be greater than one when there will be more than one "0"
            if s[left] == "0":
                curr -= 1
            left += 1
        ans = max(ans, right - left + 1)

    return ans

s = "11001011"
print(f"the longest substring contains at most one zero of string {s} is {find_length(s)}")