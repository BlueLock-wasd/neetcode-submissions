class Solution:
    def isAnagram(self, s: str, t: str) -> bool:     
        a = sorted(s)
        b = sorted(t)
        return a == b
        
        
        """speed = 'O(n2)'
        memory = 'O(n2)'
        str1 = {}
        str2 = {}
        for char in s:
            str1[char] = str1.get(char, 0) + 1
        for char in t:
            str2[char] = str2.get(char, 0) + 1
        if str1 == str2:
            return True
        return False"""