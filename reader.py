def file_exists(filename):
    """
    Проверяет существование и доступность файла для чтения.
    """
    try:
        file = open(filename, 'r', encoding='cp1251')
        file.close()
        return True
    except OSError:
        return False


def convert_bool(value):
    """
    Преобразует строковое значение 'True' / 'False' в логический тип.
    """
    if value == 'True':
        return True
    if value == 'False':
        return False
    return None


def parse_record(line):
    """
    Разбирает одну строку CSV-файла и возвращает словарь записи.
    В случае ошибки возвращает None.
    """
    parts = line.strip().split(',')
    if len(parts) != 11:
        return None

    benefit = convert_bool(parts[10])
    if benefit is None:
        return None

    try:
        return {
            'surname': parts[0],
            'name': parts[1],
            'patronymic': parts[2],
            'street': parts[3],
            'house': int(parts[4]),
            'flat': int(parts[5]),
            'floor': int(parts[6]),
            'total_area': float(parts[7]),
            'living_area': float(parts[8]),
            'people': int(parts[9]),
            'benefit': benefit
        }
    except ValueError:
        return None


def read_csv(filename):
    """
    Считывает CSV-файл с данными о квартиросъёмщиках
    и возвращает список корректных записей.
    """
    records = []

    if not file_exists(filename):
        print('Файл не найден')
        return records

    file = open(filename, 'r', encoding='cp1251')
    lines = file.readlines()
    file.close()

    # Пропускаем заголовок
    for i in range(1, len(lines)):
        record = parse_record(lines[i])
        if record is not None:
            records.append(record)

    return records
