def swap_sum(A, B):
    total_a = sum(A)
    total_b = sum(B)

    gap = 10 - (total_b - total_a)
    if gap % 2 != 0:
        return None

    needed = gap // 2

    p = 0
    q = 0
    while p < len(A) and q < len(B):
        diff = A[p] - B[q]
        if diff == needed:
            return (p, q)
        elif diff < needed:
            p += 1
        else:
            q += 1

    return None
