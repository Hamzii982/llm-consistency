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


# Result cached on: 09/02/2024 - 20:31:28 GMT
# Edit distance: 419

# Experiment performed on: 05/03/2024 - 15:57:56 GMT

# Same output for all test cases
