def ind_maxlist(a):
    if len(a) == 1:
        return 0
    else:
        max_index_rest = ind_maxlist(a[1:])
        if a[0] > a[max_index_rest + 1]:
            return 0
        else:
            return max_index_rest + 1