class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        while f2 < N:
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
        if f2 == N:
            l.append(N)
        return l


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


# Result cached on: 02/12/2023 - 23:07:57 GMT

# Experiment performed on: 03/12/2023 - 09:17:32 GMT

# Expected output for 5_inp.txt:
# 0 1 1 2
# Actual output:
# 0 1 1 2 2
