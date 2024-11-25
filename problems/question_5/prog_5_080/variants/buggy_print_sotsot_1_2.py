def top_k(lst, k):
    sotsot = []
    while len(sotsot) <= k:
        sotsot.append(max(lst))
        lst.remove(max(lst))
        print(sotsot)
    return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 9: inserted print(sotsot)
