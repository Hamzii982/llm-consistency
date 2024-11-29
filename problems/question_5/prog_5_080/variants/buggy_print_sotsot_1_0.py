def top_k(lst, k):
    sotsot = []
    while len(sotsot) <= k:
        print(sotsot)
        sotsot.append(max(lst))
        lst.remove(max(lst))
    return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(sotsot)
