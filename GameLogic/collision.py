def segments_intersect(a1, a2, b1, b2) -> bool:
    d1 = cross(a1, a2, b1)
    d2 = cross(a1, a2, b2)
    d3 = cross(b1, b2, a1)
    d4 = cross(b1, b2, a2)

    if d1 * d2 < 0 and d3 * d4 < 0:
        return True
    return False

def cross(p, q, r):
    vector_pq = (p[0] - q[0]), (p[1] - q[1])
    vector_pr = (p[0] - r[0]), (p[1] - r[1])
    return vector_pq[0] * vector_pr[1] - vector_pq[1] * vector_pr[0]