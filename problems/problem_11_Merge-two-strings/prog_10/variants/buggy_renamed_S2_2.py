class Solution:

    def merge(self, S1, renamed_S2):
        result = ""
        for i in range(min(len(S1), len(renamed_S2))):
            result += S1[i] + renamed_S2[i]
        if len(S1) > len(renamed_S2):
            result += S1[len(S1) - len(renamed_S2) + 1 :]
        elif len(S1) < len(renamed_S2):
            result += renamed_S2[len(renamed_S2) - len(S1) + 1 :]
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
# Renamed S2 to renamed_S2
