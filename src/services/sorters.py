def sort_by_altitude(aeroplanes: list) -> list:
    """Сортировка самолётов по высоте по убыванию."""

    return sorted(
        aeroplanes,
        key=lambda plane: plane.altitude,
        reverse=True
    )


def get_top_n(aeroplanes: list, n: int) -> list:
    """Возвращает N самых высоких самолётов."""

    sorted_aeroplanes = sort_by_altitude(aeroplanes)

    return sorted_aeroplanes[:n]
