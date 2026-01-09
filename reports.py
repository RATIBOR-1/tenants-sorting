def format_benefit(value):
    """
    Преобразует логическое значение льготы
    в читаемый вид.
    """
    if value:
        return 'Да'
    return 'Нет'


def make_address(record):
    """
    Формирует строку адреса квартиры.
    """
    return f"{record['street']} {record['house']}, кв. {record['flat']}"


def get_column_widths(records):
    """
    Определяет ширину столбцов таблицы
    на основе содержимого записей.
    """
    widths = {
        'num': 3,
        'surname': 10,
        'name': 8,
        'patronymic': 12,
        'address': 20,
        'floor': 5,
        'total_area': 7,
        'living_area': 7,
        'people': 5,
        'benefit': 7
    }

    for record in records:
        widths['surname'] = max(widths['surname'], len(record['surname']))
        widths['name'] = max(widths['name'], len(record['name']))
        widths['patronymic'] = max(widths['patronymic'], len(record['patronymic']))
        widths['address'] = max(widths['address'], len(make_address(record)))

    return widths


def print_separator(widths):
    """Печатает горизонтальную линию таблицы."""
    line = '+'
    for key in widths:
        line += '-' * (widths[key] + 2) + '+'
    print(line)


def print_header(widths):
    """Печатает заголовок таблицы."""
    print_separator(widths)
    print(
        f"| {'№'.ljust(widths['num'])} "
        f"| {'Фамилия'.ljust(widths['surname'])} "
        f"| {'Имя'.ljust(widths['name'])} "
        f"| {'Отчество'.ljust(widths['patronymic'])} "
        f"| {'Адрес'.ljust(widths['address'])} "
        f"| {'Этаж'.ljust(widths['floor'])} "
        f"| {'Общ.'.ljust(widths['total_area'])} "
        f"| {'Жил.'.ljust(widths['living_area'])} "
        f"| {'Чел.'.ljust(widths['people'])} "
        f"| {'Льгота'.ljust(widths['benefit'])} |"
    )
    print_separator(widths)


def print_row(index, record, widths):
    """Печатает одну строку таблицы."""
    print(
        f"| {str(index).ljust(widths['num'])} "
        f"| {record['surname'].ljust(widths['surname'])} "
        f"| {record['name'].ljust(widths['name'])} "
        f"| {record['patronymic'].ljust(widths['patronymic'])} "
        f"| {make_address(record).ljust(widths['address'])} "
        f"| {str(record['floor']).ljust(widths['floor'])} "
        f"| {str(record['total_area']).ljust(widths['total_area'])} "
        f"| {str(record['living_area']).ljust(widths['living_area'])} "
        f"| {str(record['people']).ljust(widths['people'])} "
        f"| {format_benefit(record['benefit']).ljust(widths['benefit'])} |"
    )


def print_report(records):
    """
    Печатает список записей в виде форматированной таблицы.
    """
    if not records:
        print('Список пуст')
        return

    widths = get_column_widths(records)
    print_header(widths)

    index = 1
    for record in records:
        print_row(index, record, widths)
        index += 1

    print_separator(widths)
    print(f"Всего записей: {len(records)}")
