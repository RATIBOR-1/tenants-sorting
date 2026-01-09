def has_benefit(record):
    """
    Проверяет наличие льготы у квартиросъёмщика.
    """
    return record['benefit']


def area_in_range(record, n1, n2):
    """
    Проверяет, входит ли общая площадь квартиры
    в заданный диапазон.
    """
    return n1 <= record['total_area'] <= n2
