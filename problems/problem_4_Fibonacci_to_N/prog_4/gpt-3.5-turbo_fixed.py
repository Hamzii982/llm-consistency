class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
            else:
                break
        return arr
