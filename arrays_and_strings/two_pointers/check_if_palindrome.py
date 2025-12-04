def check_if_palindrome(s):
    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True

s = "aceba"
print(f"is {s} a palindrome? {check_if_palindrome(s)}")