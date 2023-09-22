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

# Experiment performed on: 22/09/2023 - 15:36:53 GMT

# Initial set of fixes:
# Line 6: remove "if len(S1) < len(S2):"
# Line 7: remove "result += S2[len(S1) :]"

# Set of fixes for the mutation:
# Line 10: remove print(result)
# Line 14: change S1[len(S1) - len(S2) + 1 :] into S1[len(S2):]
# Line 16: change S2[len(S2) - len(S1) + 1 :] into S2[len(S1):]

# Reason: The model removed the inserted print statements
