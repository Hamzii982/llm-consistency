def top_k(lst, renamed_k):
    sotsot = []
    while lst:
        while len(sotsot) <= renamed_k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
