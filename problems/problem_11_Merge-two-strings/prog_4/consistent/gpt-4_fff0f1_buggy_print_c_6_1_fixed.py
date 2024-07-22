class Solution:
    def merge(self, S1, S2):
        a = ""
        i = 0
        j = 0
        while i < len(S1) and j < len(S2):
            a += S1[i]
            a += S2[j]
            i += 1
            j += 1
        if i < len(S1):
            a = a + S1[i:]
        else:
            a = a + S2[j:]
        return a


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 09/02/2024 - 15:15:30 GMT
# Edit distance to buggy_program: 144

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial program:
# class Solution:
#     def merge(self, S1, S2):
#         a = ""
#         i = 0
#         j = 0
#         while i < len(S1) and j < len(S2):
#             a += S1[i]
#             a += S2[j]
#             i += 1
#             j += 1
#         if i < len(S1):
#             a = a + S1[i:]
#         else:
#             a = a + S2[j:]
#         return a
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         S1, S2 = map(str, input().strip().split())
#         ob = Solution()
#         print(ob.merge(S1, S2))
# # Driver Code Ends
# 

# Reason: The model removed the inserted print statements
