class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        for i in range(1, n):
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


# Result cached on: 26/11/2023 - 07:02:46 GMT
# Edit distance: 6

# Experiment performed on: 27/11/2023 - 11:25:50 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
