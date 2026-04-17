from typing import Self

class Direction():
    """ Classe de suporte para implementar mudanças de direções do agente.

    Utiliza o atributo d para indicar a direção da seguinte forma:
      cima: d = 0
      esquerda: d = 1
      baixo: d = 2
      direita: d = 3
    """

    def __init__(self, d: int = 0):
        """ Inicializa a direção com o valor padrão cima. """
        self.d = d

    def __add__(self, other: Self):
        """ Somar duas direções é o mesmo que virar uma direção no sentido da outra """

        if not isinstance(other, Direction):
            return NotImplemented

        result = Direction(self.d)
        result.turn(other.d)
        return result

    def __sub__(self, other: Self):
        """ Subtrair duas direções é o mesmo que virar uma direção no sentido oposto ao da outra """

        if not isinstance(other, Direction):
            return NotImplemented

        result = Direction(self.d)
        result.turn(-other.d)
        return result

    def turn(self, quantidade: int):
        """ Vira a direção de acordo com a quantidade de giros no sentido anti-horário. """
        self.d += quantidade
        self.d = self.d % 4

    def turn_right(self):
        self.turn(-1)

    def turn_left(self):
        self.turn(1)

    def turn_back(self):
        self.turn(2)

    @property
    def name(self) -> str:
        return ["up", "left", "down", "right"][self.d]

    def copy(self) -> Self:
        return Direction(self.d)
