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


# Result cached on: 09/02/2024 - 20:32:22 GMT
# Edit distance: 423

# Experiment performed on: 04/03/2024 - 13:17:56 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
