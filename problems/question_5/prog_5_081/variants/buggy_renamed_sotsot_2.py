def top_k(lst, k):
    renamed_sotsot = []
    while lst:
        while len(renamed_sotsot) <= k:
            renamed_sotsot.append(max(lst))
            lst.remove(max(lst))
        return renamed_sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed sotsot to renamed_sotsot
