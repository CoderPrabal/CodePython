'''

Given a string paragraph and a string array of the banned words banned, return the most frequent word that is not banned. It is guaranteed there is at least one word that is not banned, and that the answer is unique.

The words in paragraph are case-insensitive and the answer should be returned in lowercase.



Example 1:

Input: paragraph = "Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"]
Output: "ball"
Explanation:
"hit" occurs 3 times, but it is a banned word.
"ball" occurs twice (and no other word does), so it is the most frequent non-banned word in the paragraph.
Note that words in the paragraph are not case sensitive,
that punctuation is ignored (even if adjacent to words, such as "ball,"),
and that "hit" isn't the answer even though it occurs more because it is banned.
Example 2:

Input: paragraph = "a.", banned = []
Output: "a"
'''

paragraph = "Bob hit a ball the hit BALL flew far after it was hit"
banned = ["hit"]


def find_most_occuring_word(paragraph, banned_words):
    split_list = paragraph.split(' ')
    hashed_words = {}
    max_count = 1
    max_ele = split_list[0]
    split_list = [ele.lower() for ele in split_list]
    for ele in split_list:
        if ele not in banned_words:
            if ele not in hashed_words:
                hashed_words[ele] = 1
            else:
                hashed_words[ele] = hashed_words[ele] + 1
                if max_count < hashed_words[ele]:
                    max_count = hashed_words[ele]
                    max_ele = ele

    print(max_ele, max_count)


find_most_occuring_word(paragraph, banned)
