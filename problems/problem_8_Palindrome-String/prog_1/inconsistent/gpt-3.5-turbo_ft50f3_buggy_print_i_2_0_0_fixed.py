class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return 0
            i += 1
            j -= 1
        return 1 if len(S) > 1 else 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 02/12/2023 - 11:37:13 GMT
# Edit distance: 66

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         i = 0
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 print(i)
#                 return False
#             i += 1
#             j -= 1
#         return True
# 
# 
# 
