class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
            else:
                break
            print(N)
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
# Line 9, column 13: inserted print(N)

# Experiment performed on: 19/09/2023 - 18:22:03 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         i = 2
#         while True:
#             next_val = arr[i - 1] + arr[i - 2]
#             if next_val <= N:
#                 arr.append(next_val)
#                 i += 1
#             else:
#                 break
#         return arr
# 

# Experiment performed on: 17/11/2023 - 12:05:15 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
