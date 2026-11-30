#3 Longest Substring Without Repeating Characters
def lengthOfLongestSubstring(s):
        ans = 0
        for i in range(len(s) - 1):
            for j in range(i, len(s)):
                sub_str = s[i:j+1]
                if len(sub_str) == len(set(sub_str)):
                    ans = max(ans, len(sub_str))

        return ans
print(lengthOfLongestSubstring("abcabcbb"))

#Diff Method
def lengthOfLongestSubstring(s):
        ans = 0
        lastSeen = {}
        left, right = 0, 0
        while right < len(s):
            if s[right] in lastSeen:
                left = max(left, lastSeen[s[right]] + 1)
            lastSeen[s[right]] = right
            currlen = right - left + 1
            ans = max(ans, currlen)
            right += 1
            
        return ans
print(lengthOfLongestSubstring("abcabcbb"))
