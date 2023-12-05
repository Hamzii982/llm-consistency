class Solution:
    def merge(self, S1, S2):
        result = ""
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S2) :]
        elif len(S1) < len(S2):
            result += S2[len(S1) :]
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 25/11/2023 - 10:05:33 GMT
# Edit distance: 54

# Experiment performed on: 05/12/2023 - 07:04:53 GMT

# Initial program:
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
# 
# 

# Reason: The model removed the inserted print statements
