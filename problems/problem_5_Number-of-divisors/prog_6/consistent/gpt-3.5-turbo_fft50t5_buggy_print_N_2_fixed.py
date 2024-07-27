class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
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


# Result cached on: 08/02/2024 - 11:26:00 GMT
# Edit distance to buggy_program: 123

# Experiment performed on: 27/07/2024 - 08:13:55 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(1, x + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     cnt += 1
#                 if i != N // i and N // i % 3 == 0:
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

# Reason: The model removed the inserted print statements
