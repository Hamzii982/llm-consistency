class Solution:

    def merge(self, renamed_S1, S2):
        result = ""
        for i in range(min(len(renamed_S1), len(S2))):
            result += renamed_S1[i] + S2[i]
        if len(renamed_S1) > len(S2):
            result += renamed_S1[len(renamed_S1) - len(S2) + 1 :]
        elif len(renamed_S1) < len(S2):
            result += S2[len(S2) - len(renamed_S1) + 1 :]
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
# Renamed S1 to renamed_S1
