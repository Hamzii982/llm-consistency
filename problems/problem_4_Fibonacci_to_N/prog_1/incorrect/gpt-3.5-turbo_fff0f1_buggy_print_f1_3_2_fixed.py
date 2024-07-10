class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(2, N + 1):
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


# Result cached on: 29/01/2024 - 21:07:13 GMT
# Edit distance to buggy_program: 1

# Experiment performed on: 09/07/2024 - 17:43:52 GMT

# Expected output for 1_inp.txt:
# 0 1 1
# Actual output:
# 0 1
