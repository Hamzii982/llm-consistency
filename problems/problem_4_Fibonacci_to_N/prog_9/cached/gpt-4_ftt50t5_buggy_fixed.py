class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        a = 0
        b = 1
        while b <= N:
            a, b = (b, a + b)
            ans.append(b)
        return ans[:-1]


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


# Result cached on: 15/07/2024 - 13:57:08 GMT
# Edit distance to buggy_program: 199
# Edit distance to manually_written_solution: 199
