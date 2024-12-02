class Solution:

    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        if N == 1:
            ans.append(0)
            ans.append(1)
            ans.append(1)
        renamed_a = 1
        b = 1
        c = renamed_a + b
        while c <= N:
            ans.append(c)
            renamed_a, b = (b, c)
            c = renamed_a + b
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


# Mutations:
# Renamed a to renamed_a
