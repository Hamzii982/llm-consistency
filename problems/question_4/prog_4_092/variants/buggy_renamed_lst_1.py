def sort_age(renamed_lst):
    answer = []
    for i in range(0, len(renamed_lst), -1):
        biggest = renamed_lst[i]
        for a in range(i):
            if renamed_lst[a][1] > biggest[1]:
                biggest = renamed_lst[a]
        answer += biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
