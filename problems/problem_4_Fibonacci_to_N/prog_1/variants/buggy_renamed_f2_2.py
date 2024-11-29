class Solution:

    def nFibonacci(self, N):
        f1 = 0
        renamed_f2 = 1
        l = [f1, renamed_f2]
        for i in range(1, N + 1):
            sum = f1 + renamed_f2
            l.append(sum)
            f1 = renamed_f2
            renamed_f2 = sum
        return l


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
# Renamed f2 to renamed_f2
