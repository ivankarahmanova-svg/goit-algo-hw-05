import timeit
def kmp_search(text, pattern):
    def compute_lps(pattern):
        lps = [0] * len(pattern)
        j = 0
        for i in range(1, len(pattern)):
            while j > 0 and pattern[i] != pattern[j]:
                j = lps[j - 1]
            if pattern[i] == pattern[j]:
                j += 1
                lps[i] = j
        return lps
    lps = compute_lps(pattern)
    j = 0
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j +=1
        if j == len(pattern):
            return i - j + 1
    return -1
def rabin_karp_search(text, pattern, prime=101):
    d = 256
    m = len(pattern)
    n = len(text)
    if m > n:
        return -1
    p = 0       
    t = 0
    h = 1
    for _ in range(m - 1):
        h = (h * d) % prime
    for i in range(m):
        p = (d * p + ord(pattern[i])) % prime
        t = (d * t + ord(text[i])) % prime
    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % prime
            if t < 0:
                t += prime
    return -1
def boyer_moore_search(text, pattern):
    def build_last(pattern):
        last = {}
        for i in range(len(pattern)):
            last[pattern[i]] = i
        return last
    last = build_last(pattern)
    n = len(text)
    m = len(pattern)
    i = m - 1
    j = m - 1
    while i < n:
        if text[i] == pattern[j]:
            if j == 0:
                return i
            else:
                i -= 1
                j -= 1
        else:
            l = last.get(text[i], -1)
            i += m - min(j, l + 1)
            j = m - 1
    return -1
# Завантаження текстів
with open('article1.txt', 'r', encoding='cp1251') as f:
    text1 = f.read()
with open('article2.txt', 'r', encoding='utf-8-sig') as f:
    text2 = f.read()
print(len(text1), len(text2))  # перевірка, чи текст зчитано
# Визначення підрядків
pattern_exists_1 = "винахід"     # слово, що є у статті 1
pattern_absent_1 = "qwertyuiop"  # вигаданий рядок
pattern_exists_2 = "технології"  # слово, що є у статті 2
pattern_absent_2 = "ghjkl"   # вигаданий рядок
def measure_time(func, text, pattern):
    return timeit.timeit(lambda: func(text, pattern), number=100)
algorithms = {
    "Boyer-Moore": boyer_moore_search,
    "KMP": kmp_search,
    "Rabin-Karp": rabin_karp_search
}
results = {}
for name, func in algorithms.items():
    results[name] = {
        "article1_exists": measure_time(func, text1, pattern_exists_1),
        "article1_absent": measure_time(func, text1, pattern_absent_1),
        "article2_exists": measure_time(func, text2, pattern_exists_2),
        "article2_absent": measure_time(func, text2, pattern_absent_2),
        }
        
print("\nЧас виконання пошуку (секунди, 100 запусків):\n")
print("{:<15} {:<20} {:<20} {:<20} {:<20}".format("Алгоритм", "Стаття1 (існ.)", "Стаття1 (відсутн.)", "Стаття2 (існ.)", "Стаття2 (відсутн.)"))
print("-" * 95)
for algo, times in results.items():
    print("{:<15} {:<20.6f} {:<20.6f} {:<20.6f} {:<.6f}".format(
        algo,
        times["article1_exists"],
        times["article1_absent"],
        times["article2_exists"],
        times["article2_absent"]
    ))
