class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        while b <= n:
            a, b = (b, a + b)
            k.append(b)
        if k[-1] > n:
            k.pop()
        return k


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


# Result cached on: 04/03/2024 - 11:34:16 GMT
# Edit distance to buggy_program: 93

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
