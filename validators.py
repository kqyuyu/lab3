def check_cinema(cinema):
    if not cinema:
        raise ValueError(f"Кинотеатр не найден")

def check_hall(hall, hall_id, cinema_name=None):
    if not hall:
        if cinema_name:
            raise ValueError(f"Зал '{hall_id}' не найден в '{cinema_name}'")
        else:
            raise ValueError(f"Зал '{hall_id}' не найден")

def check_hall_free(hall, hall_id):
    if hall.status != "свободен":
        raise ValueError(f"Зал '{hall_id}' {hall.status}")