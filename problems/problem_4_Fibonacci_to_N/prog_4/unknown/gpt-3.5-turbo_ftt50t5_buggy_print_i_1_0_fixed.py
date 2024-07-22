class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        i = 2
        while True:
            if arr[-1] + arr[-2] <= N:
                arr.append(arr[-1] + arr[-2])
            else:
                break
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


# Result cached on: 08/07/2024 - 11:33:34 GMT
# Edit distance to buggy_program: 44

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
