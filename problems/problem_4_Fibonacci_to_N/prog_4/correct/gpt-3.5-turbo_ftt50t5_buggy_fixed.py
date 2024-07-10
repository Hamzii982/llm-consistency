class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        i = 2
        while True:
            next_fib = arr[i - 1] + arr[i - 2]
            if next_fib <= N:
                arr.append(next_fib)
                i += 1
            else:
                break
        return arr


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


# Result cached on: 08/07/2024 - 11:32:58 GMT
# Edit distance to buggy_program: 79

# Experiment performed on: 09/07/2024 - 17:50:13 GMT

# Same output for all test cases
