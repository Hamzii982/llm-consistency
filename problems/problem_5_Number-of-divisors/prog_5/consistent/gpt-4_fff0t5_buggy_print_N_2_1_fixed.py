class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    ans += 1
                if i != N // i and N // i % 3 == 0:
                    ans += 1
            i += 1
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 09/02/2024 - 15:29:24 GMT
# Edit distance: 23

# Experiment performed on: 29/02/2024 - 16:41:32 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, N):
#         ans = 0
#         i = 1
#         while i * i <= N:
#             if N % i == 0:
#                 if i % 3 == 0:
#                     ans += 1
#                 if i != N // i and N // i % 3 == 0:
#                     ans += 1
#             i += 1
#         return ans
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
