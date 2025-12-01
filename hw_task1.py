import sys
import os

def copy_sorted(src_dir, dest_root):
    """Рекурсивно обходить src_dir; файли копіює в dest_root/<розширення>/ім'я."""
    try:
        for name in os.listdir(src_dir):
            p = os.path.join(src_dir, name)
            if os.path.isdir(p) and not os.path.islink(p):
                # Рекурсія для піддиректорій
                copy_sorted(p, dest_root)
            elif os.path.isfile(p):
                # Папка за розширенням (без крапки); без розширення -> 'no_ext'
                ext = os.path.splitext(name)[1].lower().lstrip('.') or 'no_ext'
                target_dir = os.path.join(dest_root, ext)
                try:
                    os.makedirs(target_dir, exist_ok=True)
                    target_path = os.path.join(target_dir, name)
                    with open(p, 'rb') as fsrc, open(target_path, 'wb') as fdst:
                        while True:
                            chunk = fsrc.read(1024 * 1024)
                            if not chunk:
                                break
                            fdst.write(chunk)
                except PermissionError:
                    print(f"[WARN] Немає доступу до файлу: {p}")
                except OSError as e:
                    print(f"[WARN] Помилка копіювання {p}: {e}")
    except PermissionError:
        print(f"[WARN] Немає доступу до директорії: {src_dir}")
    except OSError as e:
        print(f"[WARN] Помилка читання директорії {src_dir}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Використання: python hw_task1.py /шлях/до/src [/шлях/до/dest]")
        sys.exit(1)

    src = os.path.abspath(sys.argv[1])
    dest = os.path.abspath(sys.argv[2]) if len(sys.argv) >= 3 else os.path.abspath("dist")

    if not os.path.exists(src) or not os.path.isdir(src):
        print(f"Помилка: {src} не існує або не є директорією")
        sys.exit(1)

    os.makedirs(dest, exist_ok=True)
    copy_sorted(src, dest)
    print(f"Готово. Скопійовано до: {dest}")

if __name__ == "__main__":
    main()
