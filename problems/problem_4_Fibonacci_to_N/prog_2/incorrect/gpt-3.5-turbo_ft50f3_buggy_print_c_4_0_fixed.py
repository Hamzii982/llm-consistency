class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c < n:
            k.append(c)
            c = a + b
            a = b
            b = c
        if n in k:
            k.append(n)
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


# Result cached on: 03/12/2023 - 08:57:35 GMT

# Experiment performed on: 03/12/2023 - 09:17:35 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5
# Actual output:
# 0 1 0 1 2 3
