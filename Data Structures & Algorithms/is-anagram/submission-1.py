class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sDict, tDict = {}, {}
        for char in s:
            sDict[char] = sDict.get(char,0) + 1
        for chat in t:
            tDict[chat] = tDict.get(chat,0) + 1
        if sDict == tDict:
            return True
        else:
            return False