class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] <= N:
            arr.append(arr[-1] + arr[-2])
        if N in arr:
            return arr
        else:
            arr.pop()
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


# Result cached on: 08/02/2024 - 11:38:09 GMT
# Edit distance to buggy_program: 102

# Experiment performed on: 27/07/2024 - 08:13:55 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] <= N:
#             arr.append(arr[-1] + arr[-2])
#         if N in arr:
#             return arr
#         else:
#             arr.pop()
#             return arr
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         N = int(input())
#         ob = Solution()
#         ans = ob.nFibonacci(N)
#         for i in ans:
#             print(i, end=" ")
#         print()
# # Driver Code Ends
# 

# Reason: The model removed the inserted print statements
