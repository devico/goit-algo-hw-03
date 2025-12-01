def move(pegs, src, dst):
    """Перемістити верхній диск зі стрижня src на стрижень dst і вивести стан."""
    disk = pegs[src].pop()
    pegs[dst].append(disk)
    print(f"Перемістити диск з {src} на {dst}: {disk}")
    print(f"Проміжний стан: {pegs}")

def hanoi(n, src, aux, dst, pegs):
    """Рекурсивно перемістити n дисків зі стрижня src на dst, використовуючи aux."""
    if n == 0:
        return
    # 1) Перенести n-1 дисків на допоміжний стрижень
    hanoi(n - 1, src, dst, aux, pegs)
    # 2) Перемістити найбільший з поточної групи диск
    move(pegs, src, dst)
    # 3) Перенести n-1 дисків з допоміжного на кінцевий
    hanoi(n - 1, aux, src, dst, pegs)

def main():
    try:
        n = int(input("Вкажіть кількість дисків n: ").strip())
        if n < 0:
            raise ValueError
    except ValueError:
        print("Будь ласка, введіть невід’ємне ціле число.")
        return

    # Найбільший диск позначимо більшим числом; верхній — праворуч
    pegs = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }

    print(f"Початковий стан: {pegs}")
    hanoi(n, 'A', 'B', 'C', pegs)
    print(f"Кінцевий стан: {pegs}")

if __name__ == "__main__":
    main()
