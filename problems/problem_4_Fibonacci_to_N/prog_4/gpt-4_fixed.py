class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] + arr[-2] <= N:
            arr.append(arr[-1] + arr[-2])
        return arr


# Result cached on: 19/09/2023 - 18:21:30 GMT
