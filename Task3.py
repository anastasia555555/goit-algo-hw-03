def hanoi(n, source, auxiliary, target, rods):
    if n == 1:
        disk = rods[source].pop()
        rods[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {rods}")
        return

    hanoi(n - 1, source, target, auxiliary, rods)
    hanoi(1, source, auxiliary, target, rods)
    hanoi(n - 1, auxiliary, source, target, rods)


def main():
    n = int(input("Введіть кількість дисків: "))

    rods = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }

    print(f"Початковий стан: {rods}")
    hanoi(n, 'A', 'B', 'C', rods)
    print(f"Кінцевий стан: {rods}")


if __name__ == "__main__":
    main()