def filter_by_country(aeroplanes: list, country: str) -> list:
    """Фильтрация самолётов по стране регистрации."""

    return [
        plane
        for plane in aeroplanes
        if plane.country.lower() == country.lower()
    ]
