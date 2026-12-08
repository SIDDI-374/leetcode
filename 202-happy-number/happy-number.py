class Solution(object):
    def isHappy(self, n):
        while n!= 1 and n!= 4:
            sum = 0
            while n:
                d = n%10
                sum += d**2
                n //= 10
            n = sum
        return n == 1
        
        