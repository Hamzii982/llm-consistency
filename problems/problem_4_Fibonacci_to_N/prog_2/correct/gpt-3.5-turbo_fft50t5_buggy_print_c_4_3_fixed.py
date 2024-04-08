class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c <= n:
            c = a + b
            a = b
            b = c
            if c <= n:
                k.append(c)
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


# Result cached on: 08/02/2024 - 11:38:55 GMT
# Edit distance: 103

# Experiment performed on: 08/04/2024 - 12:16:07 GMT

# Same output for all test cases
