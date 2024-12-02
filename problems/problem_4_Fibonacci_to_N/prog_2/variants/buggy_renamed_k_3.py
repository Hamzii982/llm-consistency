class Solution:

    def nFibonacci(self, n):
        renamed_k = [0, 1]
        a = 0
        b = 1
        c = 0
        for i in range(1, n + 1):
            c = a + b
            a = b
            b = c
            if c <= n:
                renamed_k.append(c)
        return renamed_k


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


# Mutations:
# Renamed k to renamed_k
