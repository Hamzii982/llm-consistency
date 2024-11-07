class Solution:
    def nFibonacci(self, N):
        A = [0, 1]
        if N == 0:
            A.append(0)
        elif N == 1:
            A.append(0)
            A.append(1)
        else:
            n1 = 0
            n2 = 1
            while True:
                print(i)
                n = n1 + n2
                A.append(n)
                if n > N:
                    break
                n1 = n2
                n2 = n
        return A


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


# Result cached on: 07/11/2024 - 20:31:50 GMT

# Experiment performed on: 07/11/2024 - 20:31:50 GMT

# Same output for all test cases
