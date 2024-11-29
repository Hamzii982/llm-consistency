def top_k(renamed_lst, k):
    sotsot = []
    while renamed_lst:
        while len(sotsot) <= k:
            sotsot.append(max(renamed_lst))
            renamed_lst.remove(max(renamed_lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
