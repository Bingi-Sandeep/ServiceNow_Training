#125 Valid Palindrome
def isPalindrome(s):
        res = ""
        for ch in s:
            if ch.isalnum():
                res += ch.lower()
        rev = "".join(reversed(res))
        return res == rev
print(isPalindrome("A man, a plan, a canal: Panama"))

#Diff Method
def isPalindrome(s):
        cleaned = ""
        for ch in s:
            if (ord(ch) >= 65 and ord(ch) <= 90) or (ord(ch)in range(97, 123)) or (ord(ch) in range(48, 58)):
                cleaned += ch
        cleaned = cleaned.lower()

        rstr = ""

        l, r = 0, len(cleaned) - 1
        while l < r:
            A = cleaned[:l]
            B = cleaned[l+1 : r]
            C = cleaned[r+1:]
            rstr = A + cleaned[r]+ B + cleaned[l] + C
            l += 1
            r -= 1

        return rstr == cleaned
'''
while l < r:
            if cleaned[l] != cleaned[r]:
                return False
            l += 1
            r -= 1

        return True
'''
#based on sorted order the pointers move