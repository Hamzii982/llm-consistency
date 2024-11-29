class Solution:

    def nFibonacci(self, N):
        renamed_ans = []
        if N == 0:
            renamed_ans.append(0)
        if N == 1:
            renamed_ans.append(0)
            renamed_ans.append(1)
            renamed_ans.append(1)
        a = 1
        b = 1
        c = a + b
        while c <= N:
            renamed_ans.append(c)
            a, b = (b, c)
            c = a + b
        return renamed_ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        ans = ob.nFibonacci(N)
        for i in ans:
            print(i, end=" ")
        print()
# Driver Code Ends


# Mutations:
# Renamed ans to renamed_ans
