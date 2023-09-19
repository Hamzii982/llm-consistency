class Solution:
    def merge(self, S1, S2):
        a = ""
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                a += c[i]
                a += c[j]
            i += 1
            j -= 1
        if len(S1) > len(S2):
            a = a + S1[tis:]
            print(c)
        else:
            a = a + S2[tis:]
        return a


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 16, column 13: inserted print(c)

# Experiment performed on: 19/09/2023 - 19:58:24 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         a = ""
#         c = S1 + S2[::-1]
#         i = 0
#         j = len(c) - 1
#         tis = len(min([S1, S2]))
#         for k in range(0, tis):
#             if i != j:
#                 a += c[i]
#                 a += c[j]
#             i += 1
#             j -= 1
#         if len(S1) > len(S2):
#             a = a + S1[tis:]
#             print(c)
#         else:
#             a = a + S2[tis:]
#         return a
# 
# 
# # Result cached on: 19/09/2023 - 18:38:50 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def merge(self, S1, S2):
#         a = ""
#         c = S1 + S2[::-1]
#         i = 0
#         j = len(c) - 1
#         tis = len(min([S1, S2]))
#         for k in range(0, tis):
#             if i != j:
#                 a += c[i]
#                 a += c[j]
#             i += 1
#             j -= 1
#         if len(S1) > len(S2):
#             a = a + S1[tis:]
#         else:
#             a = a + S2[tis:]
#         return a
# 
