class Solution:

    def nFibonacci(self, N):
        renamed_A = []
        if N == 0:
            renamed_A.append(0)
        elif N == 1:
            renamed_A.append(0)
            renamed_A.append(1)
        else:
            n1 = 0
            n2 = 1
            for i in range(2, N + 1):
                n = n1 + n2
                renamed_A.append(n)
                n1 = n2
                n2 = n
        return renamed_A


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
# Renamed A to renamed_A
