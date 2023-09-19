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


# Result cached on: 19/09/2023 - 18:39:24 GMT
