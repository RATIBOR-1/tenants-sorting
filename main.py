from reader import read_csv
from sorter import shell_sort
from filters import has_benefit, area_in_range
from reports import print_report


def compare_report_1(a, b):
    """
    Сравнение для отчёта №1:
    количество проживающих (убывание),
    затем адрес (возрастание).
    """
    if a['people'] != b['people']:
        return a['people'] < b['people']
    return a['street'] + str(a['house']) > b['street'] + str(b['house'])


def compare_report_2(a, b):
    """
    Сравнение для отчёта №2:
    этаж (возрастание),
    количество проживающих (убывание),
    общая площадь (возрастание).
    """
    if a['floor'] != b['floor']:
        return a['floor'] > b['floor']
    if a['people'] != b['people']:
        return a['people'] < b['people']
    return a['total_area'] > b['total_area']


def compare_report_3(a, b):
    """
    Сравнение для отчёта №3:
    наличие льготы (возрастание),
    затем общая площадь (убывание).
    """
    if a['benefit'] != b['benefit']:
        return a['benefit'] > b['benefit']
    return a['total_area'] < b['total_area']


def get_float_input(text):
    """Безопасный ввод вещественного числа."""
    try:
        return float(input(text))
    except ValueError:
        return None


def menu():
    """Вывод текстового меню программы."""
    print('\nМЕНЮ')
    print('1 — Все квартиросъёмщики')
    print('2 — Квартиросъёмщики с льготами')
    print('3 — Квартиры по диапазону площади')
    print('0 — Выход')


def main():
    """Точка входа в программу."""
    filename = 'tenants.csv'
    data = read_csv(filename)

    if not data:
        print('Данные не загружены')
        return

    while True:
        menu()
        choice = input('Выберите пункт: ')

        if choice == '1':
            records = data[:]
            shell_sort(records, compare_report_1)
            print_report(records)

        elif choice == '2':
            records = []
            for r in data:
                if has_benefit(r):
                    records.append(r)

            shell_sort(records, compare_report_2)
            print_report(records)

        elif choice == '3':
            n1 = get_float_input('Введите N1: ')
            n2 = get_float_input('Введите N2: ')

            if n1 is None or n2 is None or n1 > n2:
                print('Некорректный диапазон')
                continue

            records = []
            for r in data:
                if area_in_range(r, n1, n2):
                    records.append(r)

            shell_sort(records, compare_report_3)
            print_report(records)

        elif choice == '0':
            print('Выход')
            break

        else:
            print('Неверный пункт меню')


if __name__ == '__main__':
    main()
