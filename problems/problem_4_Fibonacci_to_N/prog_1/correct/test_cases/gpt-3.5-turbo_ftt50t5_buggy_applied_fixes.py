class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N + 1):
            sum = f1 + f2
            l.append(sum)
            print(f1)
            f1 = f2
            f2 = sum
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


# Result cached on: 07/11/2024 - 20:31:19 GMT

# Experiment performed on: 07/11/2024 - 20:31:19 GMT

# Same output for all test cases
