class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] <= N:
            arr.append(arr[-1] + arr[-2])
        return arr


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


# Result cached on: 02/12/2023 - 09:41:42 GMT
# Edit distance: 129

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
