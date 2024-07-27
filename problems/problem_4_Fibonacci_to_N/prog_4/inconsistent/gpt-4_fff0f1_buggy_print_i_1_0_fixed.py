class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        i = 2
        while True:
            print(i)
            next_val = arr[i - 1] + arr[i - 2]
            if next_val <= N:
                arr.append(next_val)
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


# Result cached on: 09/02/2024 - 20:35:10 GMT
# Edit distance to buggy_program: 80

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] + arr[-2] <= N:
#             print(i)
#             arr.append(arr[-1] + arr[-2])
#         return arr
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
