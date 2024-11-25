def top_k(lst, k):
    sotsot = []
    while len(sotsot) <= k:
        sotsot.append(max(lst))
        print(k)
        lst.remove(max(lst))
    return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(k)
