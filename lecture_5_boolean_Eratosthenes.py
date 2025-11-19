"""
Решето Эратосфена - эффективный алгоритм для нахождения всех простых чисел до N
Сложность: O(n log log n)
Память: O(n)
"""

def sieve_of_eratosthenes(n):
    """
    Находит все простые числа от 2 до n включительно
    
    Args:
        n (int): Верхняя граница поиска
    
    Returns:
        list: Список простых чисел
    """
    # GOOD PRACTICE: Обработка граничных случаев
    if n < 2:
        return []
    
    # ШАГ 1: Создаём булеан-массив
    # Индекс i соответствует числу i
    # True означает "число простое", False - "число составное"
    # Изначально считаем все числа простыми (кроме 0 и 1)
    is_prime = [True] * (n + 1)
    is_prime[0] = False  # 0 не простое число
    is_prime[1] = False  # 1 не простое число
    
    # ШАГ 2: Применяем алгоритм решета
    # Оптимизация: достаточно проверить до √n
    # Потому что если n = a * b и a ≤ b, то a ≤ √n
    i = 2
    while i * i <= n:
        # Если текущее число i ещё не зачеркнуто (является простым)
        if is_prime[i]:
            # Зачёркиваем все кратные i, начиная с i²
            # ОПТИМИЗАЦИЯ: начинаем с i², а не с 2*i
            # потому что все меньшие кратные уже зачеркнуты ранее
            j = i * i
            while j <= n:
                is_prime[j] = False  # Отмечаем как составное число
                j += i  # Переходим к следующему кратному
        
        i += 1
    
    # ШАГ 3: Собираем все простые числа
    # GOOD PRACTICE: List comprehension для эффективного создания списка
    primes = [num for num in range(2, n + 1) if is_prime[num]]
    
    return primes


def sieve_optimized(n):
    """
    Оптимизированная версия с улучшениями производительности
    """
    if n < 2:
        return []
    
    # Оптимизация памяти: можно хранить только нечётные числа
    # Но для простоты оставим полный массив
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    # ОПТИМИЗАЦИЯ: обрабатываем 2 отдельно
    if n >= 2:
        # Зачёркиваем все чётные числа кроме 2
        for i in range(4, n + 1, 2):
            is_prime[i] = False
    
    # Проверяем только нечётные числа начиная с 3
    i = 3
    while i * i <= n:
        if is_prime[i]:
            # Зачёркиваем кратные, шаг = 2*i (только нечётные)
            for j in range(i * i, n + 1, 2 * i):
                is_prime[j] = False
        i += 2  # Переходим к следующему нечётному
    
    return [num for num in range(2, n + 1) if is_prime[num]]


def find_primes_in_range(start, end):
    """
    GOOD PRACTICE: Функция для поиска простых чисел в диапазоне
    
    Args:
        start (int): Начало диапазона (включительно)
        end (int): Конец диапазона (включительно)
    """
    if end < 2:
        return []
    
    # Находим все простые до end
    all_primes = sieve_of_eratosthenes(end)
    
    # Фильтруем по диапазону
    return [p for p in all_primes if p >= start]


# ============= ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ =============

print("=" * 60)
print("ПРИМЕР 1: Базовое использование")
print("=" * 60)

# Найти все простые числа до 30
limit = 30
primes = sieve_of_eratosthenes(limit)
print(f"Простые числа от 2 до {limit}:")
print(primes)
print(f"Всего найдено: {len(primes)} простых чисел\n")


print("=" * 60)
print("ПРИМЕР 2: Проверка булеан-массива (визуализация)")
print("=" * 60)

n = 20
is_prime = [True] * (n + 1)
is_prime[0] = is_prime[1] = False

print("Начальное состояние (все числа считаются простыми):")
for i in range(n + 1):
    print(f"{i}: {'ПРОСТОЕ' if is_prime[i] else 'составное'}", end="  ")
    if (i + 1) % 5 == 0:
        print()  # Новая строка каждые 5 чисел

print("\n\nПроцесс работы алгоритма:")
print("-" * 60)

i = 2
step = 1
while i * i <= n:
    if is_prime[i]:
        print(f"\nШаг {step}: Обрабатываем число {i}")
        marked = []
        for j in range(i * i, n + 1, i):
            if is_prime[j]:  # Отмечаем только если ещё не зачеркнуто
                is_prime[j] = False
                marked.append(j)
        print(f"  Зачёркиваем кратные {i}: {marked}")
        step += 1
    i += 1

print("\n" + "=" * 60)
print("Финальный результат:")
result = [num for num in range(2, n + 1) if is_prime[num]]
print(f"Простые числа: {result}\n")


print("=" * 60)
print("ПРИМЕР 3: Оптимизированная версия")
print("=" * 60)

limit = 100
primes_optimized = sieve_optimized(limit)
print(f"Простые числа до {limit} (оптимизированный алгоритм):")
print(primes_optimized)
print(f"Всего: {len(primes_optimized)} простых чисел\n")


print("=" * 60)
print("ПРИМЕР 4: Поиск в диапазоне")
print("=" * 60)

start, end = 50, 100
range_primes = find_primes_in_range(start, end)
print(f"Простые числа в диапазоне [{start}, {end}]:")
print(range_primes)
print(f"Всего: {len(range_primes)} простых чисел\n")


print("=" * 60)
print("ПРИМЕР 5: Сравнение производительности")
print("=" * 60)

import time

test_limit = 100000

# Базовая версия
start_time = time.time()
primes_basic = sieve_of_eratosthenes(test_limit)
time_basic = time.time() - start_time

# Оптимизированная версия
start_time = time.time()
primes_opt = sieve_optimized(test_limit)
time_opt = time.time() - start_time

print(f"Поиск простых чисел до {test_limit}:")
print(f"  Базовая версия: {time_basic:.4f} сек, найдено {len(primes_basic)} чисел")
print(f"  Оптимизированная: {time_opt:.4f} сек, найдено {len(primes_opt)} чисел")
print(f"  Ускорение: {time_basic/time_opt:.2f}x")


print("\n" + "=" * 60)
print("GOOD PRACTICES:")
print("=" * 60)
print("""
1. ✓ Обработка граничных случаев (n < 2)
2. ✓ Использование булеан-массива для эффективности
3. ✓ Оптимизация: проверка только до √n
4. ✓ Начало зачёркивания с i² вместо 2*i
5. ✓ Докстринги и комментарии для понятности
6. ✓ List comprehension для лаконичности
7. ✓ Отдельная обработка чётных чисел в оптимизированной версии
8. ✓ Модульность: разные функции для разных задач
""")