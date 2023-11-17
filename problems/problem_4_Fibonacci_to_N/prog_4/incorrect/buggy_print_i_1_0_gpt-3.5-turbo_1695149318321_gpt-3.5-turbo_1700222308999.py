class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            print(i)
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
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
# Line 5, column 13: inserted print(i)

# Experiment performed on: 19/09/2023 - 18:48:38 GMT

# Initial set of fixes:
# Line 8: remove "else"

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 11:58:28 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
