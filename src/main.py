from src.api.aeroplane_api import AeroplanesAPI
from src.models.aeroplane import Aeroplane
from src.services.sorters import get_top_n
from src.services.filters import filter_by_country
from src.storage.json_storage import JSONSaver


def user_interaction() -> None:
    api = AeroplanesAPI()

    country = input(
        "Введите страну: "
    )

    data = api.get_aeroplanes(country)

    aeroplanes = Aeroplane.cast_to_object_list(
        data["states"]
    )

    print(
        f"Найдено самолётов: {len(aeroplanes)}"
    )

    saver = JSONSaver()

    for plane in aeroplanes:
        saver.add_aeroplane(plane)

    print("Данные сохранены в JSON")

    filter_country = input(
        "Введите страну регистрации для фильтра "
        "(или Enter, чтобы пропустить): "
    )

    if filter_country:
        aeroplanes = filter_by_country(
            aeroplanes,
            filter_country
        )

        print(
            f"После фильтра найдено самолётов: {len(aeroplanes)}"
        )

    try:
        top_n = int(
            input(
                "Сколько самолётов показать по высоте? "
            )
        )

        if top_n <= 0:
            raise ValueError

    except ValueError:
        print(
            "Количество самолётов должно быть положительным числом."
        )
        return

    top = get_top_n(
        aeroplanes,
        top_n
    )

    for number, plane in enumerate(top, start=1):
        print(
            f"{number}. {plane.callsign}"
        )
        print(
            f"   Страна регистрации: {plane.country}"
        )
        print(
            f"   Высота: {plane.altitude} м"
        )
        print(
            f"   Скорость: {plane.velocity} м/с"
        )
        print()


if __name__ == "__main__":
    user_interaction()
