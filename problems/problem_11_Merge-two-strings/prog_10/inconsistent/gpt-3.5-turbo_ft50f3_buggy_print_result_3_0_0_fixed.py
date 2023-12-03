class Solution:
    def merge(self, S1, S2):
        result = ""
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S2) :]
        elif len(S1) < len(S2):
            result += S2[len(S1) :]
        else:
            result += ""
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 02/12/2023 - 18:41:13 GMT
# Edit distance: 40

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         result = ""
#         for i in range(min(len(S1), len(S2))):
#             result += S1[i] + S2[i]
#         if len(S1) > len(S2):
#             result += S1[len(S2) :]
#         elif len(S1) < len(S2):
#             print(result)
#             result += S2[len(S1) :]
#         return result
# 
# 
# 
