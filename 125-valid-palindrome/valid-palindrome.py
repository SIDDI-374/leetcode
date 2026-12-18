class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []
        for char in s:
            if char.isalnum():  # keep only letters and numbers
                chars.append(char.lower())
        
        return chars == chars[::-1]       