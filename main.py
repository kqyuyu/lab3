from models import *

def main():
    print(CinemaRegulations.get_cinema_rules())

    network = CinemaNetwork("Киномакс")

    cinema1 = Cinema("Киномакс-ТЦ Европа", "ул. Пушкина, 10")
    cinema2 = Cinema("Киномакс-Мега", "пр. Ленина, 50")

    network.add_cinema(cinema1)
    network.add_cinema(cinema2)

    hall1 = StandardHall("A1", 120, True, 10)
    hall2 = VIPHall("B2", 40, True, 80.5)
    hall3 = IMAXHall("C3", 300, 22.5, "лазерный")

    cinema1.add_hall(hall1)
    cinema1.add_hall(hall2)
    cinema2.add_hall(hall3)
    print(f"  Добавлены залы: A1, B2, C3")

    try:
        hall_duplicate = StandardHall("A1", 100, False, 8)
    except ValueError as e:
        print(f"  Ошибка: {e}")

    staff1 = Staff("Иванов И.И.", "администратор", 5.5)
    staff2 = Staff("Петрова А.С.", "техник", 3.0)
    staff3 = Staff("Сидоров А.В.", "менеджер", 7.0)

    cinema1.add_staff(staff1)
    cinema1.add_staff(staff2)
    cinema2.add_staff(staff3)

    for hall in cinema1.halls + cinema2.halls:
        print(f"  {hall.prepare_hall()}")

    for hall in cinema1.halls:
        print(f"  {staff1.manage_hall(hall)}")


    for hall in cinema1.halls + cinema2.halls:
        hall.service_hall()

    try:
        session1 = MovieSession("S001", "2024-12-20 19:00", "Аватар 3")
        session2 = MovieSession("S002", "2024-12-20 21:30", "Дюна 2")
        session3 = MovieSession("S003", "2024-12-20 20:00", "Оппенгеймер")

        network.assign_session("Киномакс-ТЦ Европа", "A1", session1)
        network.assign_session("Киномакс-ТЦ Европа", "B2", session2)
        network.assign_session("Киномакс-Мега", "C3", session3)
    except ValueError as e:
        print(f"  Ошибка: {e}")

    network.assign_staff("Киномакс-ТЦ Европа", "A1", staff1)
    network.assign_staff("Киномакс-ТЦ Европа", "B2", staff2)
    network.assign_staff("Киномакс-Мега", "C3", staff3)

    print(f"  {session1.get_session_info()}")
    print(f"  {session2}")
    print(f"  {session3}")

    for hall in cinema1.get_available_halls():
        print(f"  {hall}")

    try:
        session4 = MovieSession("S004", "2024-12-20 23:00", "Барби")
        network.assign_session("Киномакс-ТЦ Европа", "A1", session4)
    except ValueError as e:
        print(f"  Ошибка: {e}")

    print(f"  {cinema1}")
    print(f"  {cinema2}")
    print(f"  {network}")


if __name__ == "__main__":
    main()