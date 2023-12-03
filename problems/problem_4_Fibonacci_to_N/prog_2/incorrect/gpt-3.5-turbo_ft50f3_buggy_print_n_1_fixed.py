class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c < n:
            c = a + b
            a = b
            b = c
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


# Result cached on: 03/12/2023 - 08:39:57 GMT

# Experiment performed on: 03/12/2023 - 09:17:34 GMT

# Expected output for 4_inp.txt:
# 0 1 1 2 3
# Actual output:
# 0 1 1 2 3 5
