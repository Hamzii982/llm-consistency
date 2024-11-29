class Solution:

    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        renamed_b = 1
        c = 0
        for i in range(1, n + 1):
            c = a + renamed_b
            a = renamed_b
            renamed_b = c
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


# Mutations:
# Renamed b to renamed_b
