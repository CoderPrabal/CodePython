def palindrome(str, start, end):
    if start >= end:
        return "Palindrome"
    else:
        print(str, str[start], str[end])
        if str[start] != str[end]:
            return "Not a palindrome"
        else:
            start += 1
            end -= 1
    return palindrome(str, start, end)


str = "abcddcba"
print(palindrome(str, 0, len(str)-1))
