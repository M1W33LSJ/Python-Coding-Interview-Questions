def max_of_three(a):
    if len(a) < 3:
        raise ValueError("Need at least 3 numbers")
    a_sorted_asc = a.copy()
    a_sorted_desc = a.copy()
    a_sorted_asc.sort()
    a_sorted_desc.sort(reverse=True)
    product_asc = a_sorted_asc[0]*a_sorted_asc[1]*a_sorted_desc[0]
    product_desc = a_sorted_desc[0]*a_sorted_desc[1]*a_sorted_desc[2]
    return max(product_asc,product_desc)