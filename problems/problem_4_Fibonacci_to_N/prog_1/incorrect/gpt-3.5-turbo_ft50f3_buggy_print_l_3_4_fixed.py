class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
        if N <= l[-1]:
            l.append(N)
        return l[:N]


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


# Result cached on: 02/12/2023 - 09:40:24 GMT

# Experiment performed on: 02/12/2023 - 09:45:33 GMT

# Expected output for 1_inp.txt:
# 0 1 1
# Actual output:
# 0
