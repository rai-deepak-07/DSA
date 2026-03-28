def TOH(n, source, destination, aux):
    if n == 0:
        return 0

    moves = 0
    moves += TOH(n - 1, source, aux, destination)

    print(f"move disk {n} from {source} to {destination}")
    moves += 1

    moves += TOH(n - 1, aux, destination, source)

    return moves


# Main
moves = TOH(3, 'A', 'B', 'C')
print("Moves:", moves)