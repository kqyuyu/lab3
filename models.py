from abc import ABC, abstractmethod
from typing import List, Set
from datetime import datetime
from validators import check_cinema, check_hall, check_hall_free

class CinemaRegulations:
    @staticmethod
    def get_cinema_rules() -> str:
        return "че такое правила мне вообще пофиг мой кинотеатр тут все можно"


class Serviceable(ABC):
    @abstractmethod
    def service_hall(self) -> None:
        pass


class CinemaHall(ABC):
    _existing_ids: Set[str] = set()

    def __new__(cls, hall_id: str, *args, **kwargs):
        if hall_id in cls._existing_ids:
            raise ValueError(f"Зал {hall_id} уже существует")
        return super().__new__(cls)

    def __init__(self, hall_id: str, hall_type: str, capacity: int, status: str = "свободен"):
        self._hall_id = hall_id
        self._type = hall_type
        self._capacity = capacity
        self._status = status
        CinemaHall._existing_ids.add(hall_id)

    @property
    def hall_id(self):
        return self._hall_id

    @property
    def hall_type(self):
        return self._type

    @property
    def capacity(self):
        return self._capacity

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value in ["свободен", "на сеансе"]:
            self._status = value
        else:
            raise ValueError("Неверный статус")

    @abstractmethod
    def prepare_hall(self) -> str:
        pass

    def __str__(self):
        return f"Зал {self._hall_id} [{self._type}]: {self._capacity} мест, {self._status}"


class StandardHall(CinemaHall, Serviceable):
    def __init__(self, hall_id: str, capacity: int, has_acoustics: bool, rows: int):
        super().__init__(hall_id, "стандартный", capacity)
        self._has_acoustics = has_acoustics
        self._rows = rows

    @property
    def has_acoustics(self):
        return self._has_acoustics

    @property
    def rows(self):
        return self._rows

    def prepare_hall(self) -> str:
        return f"Стандартный зал {self._hall_id}: акустика {'есть' if self._has_acoustics else 'нет'}, {self._rows} рядов"

    def service_hall(self) -> None:
        self.status = "свободен"
        print(f" {self._hall_id} обслужен")


class VIPHall(CinemaHall, Serviceable):
    def __init__(self, hall_id: str, capacity: int, has_recliners: bool, area: float):
        super().__init__(hall_id, "VIP", capacity)
        self._has_recliners = has_recliners
        self._area = area

    @property
    def has_recliners(self):
        return self._has_recliners

    @property
    def area(self):
        return self._area

    def prepare_hall(self) -> str:
        return f"VIP зал {self._hall_id}: реклайнеры {'есть' if self._has_recliners else 'нет'}, площадь {self._area} кв.м"

    def service_hall(self) -> None:
        self.status = "свободен"
        print(f"  {self._hall_id} обслужен")


class IMAXHall(CinemaHall, Serviceable):
    def __init__(self, hall_id: str, capacity: int, screen_size: float, projector: str):
        super().__init__(hall_id, "IMAX", capacity)
        self._screen_size = screen_size
        self._projector = projector

    @property
    def screen_size(self):
        return self._screen_size

    @property
    def projector(self):
        return self._projector

    def prepare_hall(self) -> str:
        return f"IMAX зал {self._hall_id}: экран {self._screen_size}м, проектор {self._projector}"

    def service_hall(self) -> None:
        self.status = "свободен"
        print(f"  {self._hall_id} обслужен")


class Staff:
    def __init__(self, name: str, position: str, experience: float):
        self._name = name
        self._position = position
        self._experience = experience

    @property
    def name(self):
        return self._name

    @property
    def position(self):
        return self._position

    @property
    def experience(self):
        return self._experience

    def manage_hall(self, hall: CinemaHall) -> str:
        return f"{self._name} ({self._position}) начал работу с залом {hall.hall_id}"

    def __str__(self):
        return f"{self._name} - {self._position} (стаж: {self._experience} лет)"

class Cinema:
    def __init__(self, name: str, address: str):
        self._name = name
        self._address = address
        self._halls: List[CinemaHall] = []
        self._staff: List[Staff] = []

    @property
    def name(self):
        return self._name

    @property
    def address(self):
        return self._address

    @property
    def halls(self):
        return self._halls

    def add_hall(self, hall: CinemaHall) -> None:
        for h in self._halls:
            if h.hall_id == hall.hall_id:
                raise ValueError(f"Зал {hall.hall_id} уже есть")
        self._halls.append(hall)

    def remove_hall(self, hall_id: str) -> None:
        for i, h in enumerate(self._halls):
            if h.hall_id == hall_id:
                self._halls.pop(i)
                CinemaHall._existing_ids.discard(hall_id)
                return
        raise ValueError(f"Зал {hall_id} не найден")

    def get_available_halls(self) -> List[CinemaHall]:
        return [h for h in self._halls if h.status == "свободен"]

    def add_staff(self, staff: Staff) -> None:
        self._staff.append(staff)

    def get_staff(self) -> List[Staff]:
        return self._staff.copy()

    def __str__(self):
        return f"Кинотеатр '{self._name}', залов: {len(self._halls)}, сотрудников: {len(self._staff)}"


class MovieSession:
    def __init__(self, session_id: str, datetime_str: str, movie: str):
        self._session_id = session_id
        self._datetime = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
        self._movie = movie

    @property
    def session_id(self):
        return self._session_id

    @property
    def movie(self):
        return self._movie

    def get_session_info(self) -> str:
        return f"Сеанс #{self._session_id}: {self._movie}, {self._datetime.strftime('%d.%m.%Y %H:%M')}"

    def __str__(self):
        return self.get_session_info()


class CinemaNetwork:
    def __init__(self, name: str):
        self._name = name
        self._cinemas: List[Cinema] = []
        self._sessions: dict = {}
        self._assignments: dict = {}

    @property
    def name(self):
        return self._name

    @property
    def cinemas(self):
        return self._cinemas

    def add_cinema(self, cinema: Cinema) -> None:
        self._cinemas.append(cinema)
        self._sessions[cinema.name] = {}
        self._assignments[cinema.name] = {}

    def get_cinema(self, name: str):
        for c in self._cinemas:
            if c.name == name:
                return c
        return None

    def assign_session(self, cinema_name: str, hall_id: str, session: MovieSession) -> None:
        cinema = self.get_cinema(cinema_name)
        check_cinema(cinema)

        hall = next((h for h in cinema.halls if h.hall_id == hall_id), None)
        check_hall(hall, hall_id, cinema_name)

        check_hall_free(hall, hall_id)

        hall.status = "на сеансе"
        self._sessions[cinema_name][hall_id] = session
        print(f"  Сеанс '{session.movie}' назначен в {cinema_name}, зал {hall_id}")

    def assign_staff(self, cinema_name: str, hall_id: str, staff: Staff) -> None:
        cinema = self.get_cinema(cinema_name)
        check_cinema(cinema)

        hall = next((h for h in cinema.halls if h.hall_id == hall_id), None)
        check_hall(hall, hall_id, cinema_name)

        self._assignments[cinema_name][hall_id] = staff
        print(f"  {staff.name} назначен на зал {hall_id}")

    def __str__(self):
        return f"Сеть '{self._name}', кинотеатров: {len(self._cinemas)}"