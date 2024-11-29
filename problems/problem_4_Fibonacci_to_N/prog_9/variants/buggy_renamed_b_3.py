class Solution:

    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        if N == 1:
            ans.append(0)
            ans.append(1)
            ans.append(1)
        a = 1
        renamed_b = 1
        c = a + renamed_b
        while c <= N:
            ans.append(c)
            a, renamed_b = (renamed_b, c)
            c = a + renamed_b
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
# Renamed b to renamed_b
