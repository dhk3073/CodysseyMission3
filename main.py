def mac(data, weights):
    total = 0

    for i in range(len(data)):
        for j in range(len(data[i])):
            total += data[i][j] * weights[i][j]

    return total

if __name__ == "__main__":
    cross = [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ]

    x_filter = [
        [1, 0, 1],
        [0, 1, 0],
        [1, 0, 1]
    ]

    print(mac(cross, cross))
    print(mac(cross, x_filter))
