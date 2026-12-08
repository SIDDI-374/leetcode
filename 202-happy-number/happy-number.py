class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n!= 1 and n!= 4:
            seen.add(n)
            sum = 0
            while n>0:
                d = n%10
                sum += d**2
                n //= 10
            n = sum
        return n == 1
        
        