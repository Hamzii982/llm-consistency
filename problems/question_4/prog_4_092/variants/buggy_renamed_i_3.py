def sort_age(lst):
    answer = []
    for renamed_i in range(0, len(lst), -1):
        biggest = lst[renamed_i]
        for a in range(renamed_i):
            if lst[a][1] > biggest[1]:
                biggest = lst[a]
        answer += biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
