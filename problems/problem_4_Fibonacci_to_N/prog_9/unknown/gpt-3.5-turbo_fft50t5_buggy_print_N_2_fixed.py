class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        if N >= 1:
            ans.append(0)
            ans.append(1)
        a = 0
        b = 1
        c = a + b
        while c <= N:
            ans.append(c)
            a, b = (b, c)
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


# Result cached on: 08/02/2024 - 11:33:44 GMT
# Edit distance to buggy_program: 45

# Experiment performed on: 27/07/2024 - 08:13:55 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
