"""
Problem: Encode and Decode Strings  (https://neetcode.io/problems/string-encode-and-decode)

Brute force: join the words with a separator like "#" -> breaks as soon as a word contains "#".
Better idea: put each word's length in front: ["hello", "ab"] -> "5#hello2#ab".
             To decode, read the digits up to the first "#" (that's the length),
             then take exactly that many characters. A word may contain "#" or digits,
             because we never search inside a word.

Time:  O(n)  n = total characters; each one is visited once
Space: O(n)  the encoded string and the decoded list
Note:  result += ... can copy the whole string each time; "".join(...) is the safe O(n)
       way to build a long string: "".join(str(len(w)) + "#" + w for w in strs)
"""


class Solution:

    def encode(self, strs: list[str]) -> str:
        result = ""

        for word in strs:
            result += str(len(word)) + "#" + word

        return result

    def decode(self, s: str) -> list[str]:
        result = []
        i = 0

        while i < len(s):
            j = i

            # Find the separator
            while s[j] != "#":
                j += 1

            # Get the length of the word
            length = int(s[i:j])

            # Extract the original word
            word = s[j + 1 : j + 1 + length]

            result.append(word)

            # Move to the next encoded word
            i = j + 1 + length

        return result


if __name__ == "__main__":
    sol = Solution()
    for words in (["neet", "code", "love", "you"], ["we", "say", ":", "yes"], ["", "a#b", "12#"], []):
        encoded = sol.encode(words)
        print(repr(encoded), sol.decode(encoded) == words)   # expected: True every time
