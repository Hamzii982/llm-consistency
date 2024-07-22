class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        if N == 0:
            return [0]
        a = 0
        b = 1
        while True:
            a, b = (b, a + b)
            if b > N:
                break
            ans.append(b)
        return ans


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


# Result cached on: 04/03/2024 - 11:31:42 GMT
# Edit distance to buggy_program: 159

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = [0, 1]
#         if N == 0:
#             return [0]
#         a = 0
#         b = 1
#         while b <= N:
#             a, b = (b, a + b)
#             if b <= N:
#                 ans.append(b)
#         return ans
#         print(b)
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
