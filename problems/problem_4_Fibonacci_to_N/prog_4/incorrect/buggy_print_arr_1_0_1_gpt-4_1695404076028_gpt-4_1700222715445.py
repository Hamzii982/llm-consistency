class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
                print(arr)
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
# Line 7, column 17: inserted print(arr)

# Experiment performed on: 22/09/2023 - 17:34:36 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] + arr[-2] <= N:
#             arr.append(arr[-1] + arr[-2])
#         return arr
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] + arr[-2] <= N:
#             arr.append(arr[-1] + arr[-2])
#         return arr
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 12:05:15 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
