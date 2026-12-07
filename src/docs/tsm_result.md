@dataclass
class TsmResult:
    vertices: list[int]   # маршрут, например [1, 3, 2, 4, 1]
    distance: float       # сумма весов рёбер маршрута