class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
                return 0
        return 1


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 25/11/2023 - 21:08:26 GMT
# Edit distance: 30

# Experiment performed on: 04/12/2023 - 15:33:01 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         if len(S) % 2 != 0:
#             return 0
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 
# 
# 

# Reason: The model removed the inserted print statements
