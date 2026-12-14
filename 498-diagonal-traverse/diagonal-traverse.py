class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        #taken r,c as two pointers as 0 as value
        r= c = 0
        n = len(mat)
        m = len(mat[0])
        res = []
        #taken an if conditionto check whether the r+c %2 0 then it goes to matrix[0] when even.
        for i in range(n*m):
            res.append(mat[r][c])
            #increment the column value
            # the process done at even value
            if ((r+c) % 2== 0):
                if (c == len(mat[0])-1):
                    r += 1
                elif (r == 0):
                    c += 1
                else:
                    r -= 1
                    c += 1
            #the process done at odd value
            else:
                if (r==len(mat)-1):
                    c += 1
                elif c==0:
                    r += 1
                else:
                    r+=1
                    c-=1
        return res                           
           