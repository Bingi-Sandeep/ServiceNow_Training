#242. Valid Anagram
def isAnagram(s, t):
        return sorted(s) == sorted(t)
print(isAnagram("anagram", "nagaram"))

#Diff Method using Alphabet Count
def isAnagram(s, t):
        if len(s) != len(t):
            return False
        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        for c in count:
            if c != 0:
                return False
        return True
print(isAnagram("anagram", "nagaram"))
