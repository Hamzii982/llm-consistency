def sort_age(lst):
    renamed_final = []
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                biggest = i
        lst.remove(biggest)
        renamed_final.append(biggest)
        print(renamed_final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed final to renamed_final
