class Solution:
    def count_divisors(self, N):
        count = 0
        a = int(N**0.5) + 1
        for i in range(1, a + 1):
            if N % i == 0:
                if i % 3 == 0:
                    count = count + 1
                if N // i % 3 == 0 and N // i != i:
                    count = count + 1
        return count


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:18:44 GMT
# Edit distance to buggy_program: 150

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         a = int(N**0.5) + 1
#         for i in range(1, a + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     count = count + 1
#                 if N // i % 3 == 0 and N // i != i:
#                     count = count + 1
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
