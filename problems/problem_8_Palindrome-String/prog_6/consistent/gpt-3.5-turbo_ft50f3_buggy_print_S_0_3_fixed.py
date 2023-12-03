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
        self.Reverse(start, end, S)
        if S == list(reversed(S)):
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


# Result cached on: 02/12/2023 - 20:05:07 GMT
# Edit distance: 46

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial program:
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
#         self.Reverse(start, end, S)
#         if S == list(reversed(S)):
#             return 1
#         return 0
# 
# 
# 

# Reason: The model removed the inserted print statements
