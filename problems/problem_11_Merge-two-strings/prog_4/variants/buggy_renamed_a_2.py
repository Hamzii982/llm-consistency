class Solution:

    def merge(self, S1, S2):
        renamed_a = ""
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                renamed_a += c[i]
                renamed_a += c[j]
            i += 1
            j -= 1
        if len(S1) > len(S2):
            renamed_a = renamed_a + S1[tis:]
        else:
            renamed_a = renamed_a + S2[tis:]
        return renamed_a


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed a to renamed_a
