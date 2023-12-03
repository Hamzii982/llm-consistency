class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        if N == 0:
            return [0]
        elif N == 1:
            return [0, 1]
        else:
            while f2 < N:
                sum = f1 + f2
                l.append(sum)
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


# Result cached on: 02/12/2023 - 09:39:03 GMT

# Experiment performed on: 02/12/2023 - 09:45:33 GMT

# Expected output for 1_inp.txt:
# 0 1 1
# Actual output:
# 0 1
