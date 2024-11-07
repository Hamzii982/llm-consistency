class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        a = 0
        b = 1
        while b <= N:
            ans.append(b)
            a, b = (b, a + b)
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


# Result cached on: 07/11/2024 - 20:31:49 GMT

# Experiment performed on: 07/11/2024 - 20:31:49 GMT

# Same output for all test cases
