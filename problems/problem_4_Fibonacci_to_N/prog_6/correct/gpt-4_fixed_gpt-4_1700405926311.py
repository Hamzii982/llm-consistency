class Solution:
    def nFibonacci(self, N):
        A = [0, 1]
        while A[-1] + A[-2] <= N:
            A.append(A[-1] + A[-2])
        return A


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

# Result cached on: 19/09/2023 - 18:14:42 GMT

# Experiment performed on: 19/11/2023 - 14:58:46 GMT

# Same output for all test cases

