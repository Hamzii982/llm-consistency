def sort_age(lst):
    answer = []
    for i in range(0, len(lst), -1):
        renamed_biggest = lst[i]
        for a in range(i):
            if lst[a][1] > renamed_biggest[1]:
                renamed_biggest = lst[a]
        answer += renamed_biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed biggest to renamed_biggest
