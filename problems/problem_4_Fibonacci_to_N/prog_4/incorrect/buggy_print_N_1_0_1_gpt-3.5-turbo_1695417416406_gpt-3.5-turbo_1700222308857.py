class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
                print(N)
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


# Mutations:
# Line 7, column 17: inserted print(N)

# Experiment performed on: 22/09/2023 - 21:16:56 GMT

# Initial set of fixes:
# Line 9: remove "else"

# Set of fixes for the mutation:
# Line 7: remove print(N)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:58:28 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
