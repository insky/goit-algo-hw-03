import argparse


def hanoi_recursive(n, storage, source, target, auxiliary):
    if n == 1:
        disk = storage[source].pop()
        storage[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {storage}")
        return
    hanoi_recursive(n - 1, storage, source, auxiliary, target)
    disk = storage[source].pop()
    storage[target].append(disk)
    print(f"Перемістити диск з {source} на {target}: {disk}")
    print(f"Проміжний стан: {storage}")
    hanoi_recursive(n - 1, storage, auxiliary, target, source)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "num_disks", nargs='?', help="Number of disks (default: 3)", default=3, type=int
    )
    args = parser.parse_args()
    num_disks = args.num_disks


    source = 'A'
    target = 'C'
    auxiliary = 'B'
    storage = {'A': list(range(num_disks, 0, -1)), 'B': [], 'C': []}

    print(f"Початковий стан: {storage}")
    hanoi_recursive(num_disks, storage, source, target, auxiliary)
    print(f"Кінцевий стан: {storage}")


if __name__ == "__main__":
    main()
