def draw_rectangle(x, y, width, height):
    points = []
    # Top edge
    for i in range(x, x + width):
        points.append((i, y))
    # Right edge
    for j in range(y, y + height):
        points.append((x + width, j))
    # Bottom edge
    for i in range(x + width, x, -1):
        points.append((i, y + height))
    # Left edge
    for j in range(y + height, y, -1):
        points.append((x, j))
    return points
