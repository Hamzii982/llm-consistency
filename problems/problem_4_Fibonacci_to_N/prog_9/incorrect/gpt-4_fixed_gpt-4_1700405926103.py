class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            return ans
        ans.append(0)
        if N == 1:
            ans.append(1)
            return ans
        ans.append(1)
        a = 1
        b = 1
        c = a + b
        while c <= N:
            ans.append(c)
            a, b = b, c
            c = a + b
        return ans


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

# Result cached on: 19/09/2023 - 18:11:48 GMT

# Experiment performed on: 19/11/2023 - 14:58:46 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
