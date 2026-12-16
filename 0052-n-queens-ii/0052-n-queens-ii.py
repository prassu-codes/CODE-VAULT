class Solution:
    def totalNQueens(self, n: int) -> int: 
        cols=[False]*n 
        diag=[False]*(2*n-1)
        antidiag=[False]*(2*n-1)
        def solve(row):
            if row==n:
                return 1
            ways=0
            for col in range(n):
                d1=row-col+n-1
                d2=row+col
                if cols[col] or diag[d1] or antidiag[d2]:
                    continue
                #place queen
                cols[col]=True
                diag[d1]=True
                antidiag[d2]=True
                ways+=solve(row+1)
                #remove queen
                cols[col]=False
                diag[d1]=False
                antidiag[d2]=False
            return ways
        return solve(0)
        