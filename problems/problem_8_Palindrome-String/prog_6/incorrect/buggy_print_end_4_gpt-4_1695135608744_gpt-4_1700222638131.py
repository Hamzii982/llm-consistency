class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        rev = ob.Reverse(start, end, S)
        print(end)
        if rev == S:
            return 1
        return 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Mutations:
# Line 16, column 9: inserted print(end)

# Experiment performed on: 19/09/2023 - 15:00:08 GMT

# Fixed program:
# class Solution:
#     def Reverse(self, s, e, S):
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             S[e] = temp
#             s = s + 1
#             e = e - 1
#         return S
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         rev = self.Reverse(start, end, S.copy())
#         if rev == S:
#             return 1
#         return 0
# 

# Set of fixes:
# Line 14: replace "ob.Reverse(start, end, S)" with "self.Reverse(start, end, S.copy())"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:58 GMT

# Expected output for 11_inp.txt:
# 0

# Actual output:
# 1
