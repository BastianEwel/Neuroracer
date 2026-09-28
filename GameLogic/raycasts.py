import math

ray_length = 3000

def cast_ray(x, y, car_angle, ray_angle):
    angle = car_angle + ray_angle
    end_x = x + ray_length * math.cos(math.radians(angle))
    end_y = y - ray_length * math.sin(math.radians(angle))
    return end_x, end_y

def ray_intersect(a, b, c, d):
    vec_ba = ((b[0] - a[0]), (b[1]) - a[1])
    vec_dc = ((d[0] - c[0]), (d[1] - c[1]))

    #first case
    if cross_product(vec_ba, vec_dc) == 0:
        return None

    pq = ((c[0] - a[0]), (c[1] - a[1]))
    numerator_t = cross_product(pq, vec_dc) #t
    numerator_s = cross_product(pq, vec_ba) #s
    denominator = cross_product(vec_ba, vec_dc)

    t = numerator_t / denominator
    s = numerator_s / denominator

    if (s < 0 or s > 1) or (t < 0 or t > 1):
        return None

    x = a[0] + t * vec_ba[0]
    y = a[1] + t * vec_ba[1]

    return x,y

def cross_product(a, b):
    x_a, y_a = a[0], a[1]
    x_b, y_b = b[0], b[1]

    result = x_a * y_b - y_a * x_b
    return result

def ray_smallest_dist(center, track_segments, car_angle, ray_angle):
    center_end = cast_ray(center[0], center[1], car_angle, ray_angle)
    shortest_dist = float('inf')
    closest_point = None
    for b1, b2 in track_segments:
        intersect = ray_intersect(center, center_end, b1, b2)
        if intersect is not None:
            current_dist = math.dist(intersect, center)
            if current_dist < shortest_dist:
                shortest_dist = current_dist
                closest_point = intersect
    return shortest_dist, closest_point
