class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1]
        while f2 <= N:
            l.append(f2)
            f1, f2 = (f2, f1 + f2)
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


# Result cached on: 08/02/2024 - 11:36:46 GMT
# Edit distance to buggy_program: 87

# Experiment performed on: 09/07/2024 - 17:45:21 GMT

# Same output for all test cases
