class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        while matrix: 
            res += matrix.pop(0)
            matrix = list(zip(*matrix))[::-1]
        return res
        '''
        l = 0
        r = len(matrix[0])

        top = 0 
        bot = len(matrix)-1
        
        res = []
        while l <= r and top <= bot:
            for i in rnage(l,r+1):
                res.append(matrix[top][i])
            top += 1

            for i in rnage(top,bot+1):
                res.append(matrix[i][r])
            r -= 1

            if top < bot:
            for i in rnage(r,l-1,-1):
                res.append(matrix[bot][i])
            bot -= 1

            if l <= r:
            for i in range(bot,top-1):
                res.append(matrix[i][l])
            l += 1
        return res    
'''

