class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] <= N:
            arr.append(arr[-1] + arr[-2])
        return arr[:-1] if arr[-1] > N else arr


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


# Result cached on: 08/07/2024 - 11:34:01 GMT
# Edit distance to buggy_program: 117

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
