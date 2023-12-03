class Solution:
    def count_divisors(self, n):
        c = 0
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if i != n // i and n // i % 3 == 0:
                    c += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 02/12/2023 - 11:23:43 GMT
# Edit distance: 108

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         for i in range(1, int(n**0.5) + 1):
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if i != n // i and n // i % 3 == 0:
#                     c += 1
#         return c
# 
# 
# 

# Reason: The model removed the inserted print statements
