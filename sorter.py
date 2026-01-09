def shell_sort(data, compare):
    """
    Сортировка списка методом Шелла.
    Параметр compare — функция сравнения двух элементов.
    """
    size = len(data)
    gap = size // 2

    while gap > 0:
        for i in range(gap, size):
            temp = data[i]
            j = i

            # Сдвиг элементов до подходящей позиции
            while j >= gap and compare(data[j - gap], temp):
                data[j] = data[j - gap]
                j -= gap

            data[j] = temp
        gap //= 2
