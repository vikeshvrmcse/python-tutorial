import sys
class MatrixChainMultiplication:
    def __init__(self,p):
        self.p=p
    def matrixChaiOrdered(self):
        n=len(self.p)-1
        m=[[0 for _ in range(n)] for _ in range(n)]
        s=[[0 for _ in range(n)] for _ in range(n)]
        print(s)
        for l in range(2, n+1):
            for i in range(n-l+1):
                j=i+l-1
                m[i][j] = sys.maxsize
                for k in range(i,j):
                    q=m[i][k]+m[k+1][j]+self.p[i]*self.p[k+1]*self.p[j+1]
                    if q<m[i][j]:
                        m[i][j]=q
                        s[i][j]=k
        return m, s

    def printOptimalParenthesization(self,s,i,j):
        if i==j:
            print(f'A{i+1}',end="")
        else:
            print("(",end="")
            self.printOptimalParenthesization(s,i,s[i][j])
            self.printOptimalParenthesization(s,s[i][j]+1,j)
            print(')',end='')


class MatrixChainMemo:
    def __init__(self,p):
        self.p=p
    def matrixChainMemo(self):
        n=len(self.p)-1
        dp=[[-1] * (n+1) for _ in range(n+1)]

        def solve(i, j):
            if i==j:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            minCost=sys.maxsize
            for k in range(i,j):
                cost=solve(i,k)+solve(k+1,j)+p[i-1]*p[k]*p[j]
                minCost=min(minCost, cost)
            dp[i][j] = minCost
            return dp[i][j]
        return solve(1,n)
if __name__=='__main__':
    p = [40, 20, 30, 10, 30]
    mobj=MatrixChainMultiplication(p)
    m,s=mobj.matrixChaiOrdered()
    print(m)
    print(f"Minimum number of scalar multiplications is {m[0][len(p)-2]}")
    print("Optimal parenthesization is: ", end="")
    mobj.printOptimalParenthesization(s,0, len(p)-2)
    # p = [40, 20, 30, 10, 30]  # Dimensions: A1(40x20), A2(20x30), A3(30x10), A4(10x30)
    # data=MatrixChainMemo(p)
    # print("Minimum cost (Memoization):", data.matrixChainMemo())
    
