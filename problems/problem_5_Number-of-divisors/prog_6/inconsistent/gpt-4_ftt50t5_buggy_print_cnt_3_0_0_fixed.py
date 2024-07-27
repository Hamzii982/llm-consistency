class Solution:
    def count_divisors(self, N):
        x = int(N**0.5)
        cnt = 0
        for i in range(1, x + 1):
            if N % i == 0:
                if i % 3 == 0:
                    cnt += 1
                if i != N // i and N // i % 3 == 0:
                    cnt += 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 15/07/2024 - 11:47:52 GMT
# Edit distance to buggy_program: 122

# Experiment performed on: 27/07/2024 - 08:13:57 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(1, x + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     cnt += 1
#                 print(cnt)
#                 if N // i != i and N // i % 3 == 0:
#                     cnt += 1
#         return cnt
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         N = int(input())
#         ob = Solution()
#         print(ob.count_divisors(N))
# # Driver Code Ends
# 
