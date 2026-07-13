'''
Problem Description
Given a string B, find if it is possible to re-order the characters of the string B so that it can be represented as a concatenation of A similar strings.

Eg: B = aabb and A = 2, then it is possible to re-arrange the string as "abab" which is a concatenation of 2 similar strings "ab".

If it is possible, return 1, else return -1.
'''

'''
A = 2
B = "bbaabb"
We can re-order the given string into "abbabb".
'''


class Solution:
    # @param A : integer
    # @param B : string
    # @return an integer
    def solve(self, A, B):
        # keep a track of frequency of each character
        li = [0] * 26
        for i in B:
            li[ord(i) - 97] += 1
        for i in range(26):
            # if the frequency of a charatcer present in the string isn't divisble by A,
            # it will never be possible to represent B as concatenation of A strings
            if li[i] % A != 0:
                return -1
        return 1
