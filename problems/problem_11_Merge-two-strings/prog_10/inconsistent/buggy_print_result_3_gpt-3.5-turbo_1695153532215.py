class Solution:
    def merge(self, S1, S2):
        result = ""
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S1) - len(S2) + 1 :]
        elif len(S1) < len(S2):
            result += S2[len(S2) - len(S1) + 1 :]
        print(result)
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 10, column 9: inserted print(result)

# Experiment performed on: 19/09/2023 - 19:58:52 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         result = ""
#         for i in range(min(len(S1), len(S2))):
#             result += S1[i] + S2[i]
#         if len(S1) > len(S2):
#             result += S1[len(S2) :]
#         elif len(S1) < len(S2):
#             result += S2[len(S1) :]
#         print(result)
#         return result
# 
# 
# # Result cached on: 19/09/2023 - 18:39:24 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def merge(self, S1, S2):
#         result = ""
#         for i in range(min(len(S1), len(S2))):
#             result += S1[i] + S2[i]
#         if len(S1) > len(S2):
#             result += S1[len(S2) :]
#         elif len(S1) < len(S2):
#             result += S2[len(S1) :]
#         return result
# 
