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

# Experiment performed on: 19/09/2023 - 20:06:48 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         for i in range(2, N + 1):
#             if arr[i - 1] + arr[i - 2] <= N:
#                 arr.append(arr[i - 1] + arr[i - 2])
#                 print(N)
#             else:
#                 break
#         return arr
# 
# 
# # Result cached on: 19/09/2023 - 18:48:18 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         for i in range(2, N + 1):
#             if arr[i - 1] + arr[i - 2] <= N:
#                 arr.append(arr[i - 1] + arr[i - 2])
#             else:
#                 break
#         return arr
# 
