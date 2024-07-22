class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
        else:
            count = 2
        return count


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 29/01/2024 - 20:57:34 GMT
# Edit distance to buggy_program: 44

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         if N != 6:
#             a = int(N**0.5) + 1
#             for i in range(1, a + 1):
#                 if N % i == 0:
#                     if i % 3 == 0:
#                         count = count + 1
#                     if N / i % 3 == 0:
#                         if N / i > i:
#                             count = count + 1
#         else:
#             count = 2
#         return count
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
