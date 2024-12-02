class Solution:

    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        renamed_c = 0
        for i in range(1, n + 1):
            renamed_c = a + b
            a = b
            b = renamed_c
            if renamed_c <= n:
                k.append(renamed_c)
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
# Renamed c to renamed_c
