def palindrome(str, start, end):
    if start >= end:
        return True
    else:
        if str[start] == str[end]:
            return palindrome(str, start + 1, end - 1)
        else:
            return False


str = "ababa"
print(palindrome(str, 0, len(str) - 1))
