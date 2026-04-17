import random
from typing import Self

from direction import Direction

class Environment():
    def __init__(self, width: int = None, height: int = None, agent_position: list[int] = None, agent_direction: Direction = None, dirt_positions: set[tuple[int, int]] = None, has_obstacles: bool = False, obstacles: set[tuple[int, int]] = None):
        """ Inicializa um ambiente com os parâmetros passados ou, se não forem passados, de forma aleatória. """

        if width is None:
            width = random.randint(3, 7)
        if height is None:
            height = random.randint(2, 5)
        if agent_position is None:
            agent_position = [random.randint(0, width - 1), random.randint(0, height - 1)]
        if agent_direction is None:
            agent_direction = Direction(random.randint(0, 3))
        if dirt_positions is None:
            dirt_positions = set()
            for row in range(height):
                for col in range(width):
                    if random.random() < 0.5:
                        dirt_positions.add((col, row))
        if has_obstacles and obstacles is None:
            obstacles = set()
            for row in range(height):
                for col in range(width):
                    if [col, row] != agent_position and not (col, row) in dirt_positions and random.random() < 0.2: # não colocar obstáculos no agente, nem nas sujeiras
                        obstacles.add((col, row))
        elif not has_obstacles:
            obstacles = set()

        self.width = width
        self.height = height
        self.agent_pos = agent_position
        self.agent_direction = agent_direction
        self.last_action_worked = True
        self.dirt_positions = dirt_positions
        self.has_obstacles = has_obstacles
        self.obstacles = obstacles

    def __repr__(self) -> str:
        return str(self)

    def __str__(self) -> str:
        """ Mostra uma representação do ambiente no terminal """

        string = ""

        string += " ___" * self.width + "\n" # Coloca a primeira linha que fecha o topo do desenho
        for row in range(self.height): # Coloca as outras linhas
            for subrow in range(3): # Cada linha de casas é composta por 3 linhas de texto, então passa por cada uma delas
                for col in range(self.width): # Passa por cada coluna

                    if (col, row) in self.obstacles: # Coloca obstáculos no desenho
                        string += "|XXX"

                    elif (col, row) == self.agent_position: # Coloca o agente no desenho
                        if subrow == 0:
                            string += "| o "
                        elif subrow == 1:
                            string += "|-|-"
                        elif subrow == 2:
                            if (col, row) in self.dirt_positions:
                                string += "|/#\\"
                            else:
                                string += "|/_\\"

                    else: # Coloca as casas vazias no desenho
                        if subrow == 2:
                            if (col, row) in self.dirt_positions:
                                string += "|_#_"
                            else:
                                string += "|___"
                        else:
                            string += "|   "

                string += "|\n"

        return string

        # Exemplos de desenhos de ambiente:
        #
        # Sem obstáculos:
        #  ___ ___ ___
        # | o |   |   |
        # |-|-|   |   |
        # |/_\|_#_|___|
        # |   |   |   |
        # |   |   |   |
        # |___|___|_#_|
        # |   |   |   |
        # |   |   |   |
        # |_#_|___|___|
        #
        # Com obstáculos:
        #  ___ ___ ___ ___
        # |   |   |   |   |
        # |   |   |   |   |
        # |___|_#_|___|_#_|
        # |   |XXX| o |   |
        # |   |XXX|-|-|   |
        # |_#_|XXX|/#\|___|
        # |   |   |   |XXX|
        # |   |   |   |XXX|
        # |___|_#_|_#_|XXX|

    def act(self, action: str):
        self.last_action_worked = True
        if action == "suck": # aspirar
            self.dirt_positions.discard(self.agent_position)
            # aspirar nem sempre funciona, mas, para simplificar, tratamos como se funcionasse, pois isso não afeta os agentes
            # por isso, não alteramos a variável self.last_action_worked aqui.
        elif action == "forward": # mover para frente
            d = self.agent_direction.name
            current_pos = self.agent_pos.copy()
            if d == "up":
                self.agent_pos[1] -= 1
            elif d == "left":
                self.agent_pos[0] -= 1
            elif d == "down":
                self.agent_pos[1] += 1
            elif d == "right":
                self.agent_pos[0] += 1

            if self.agent_pos[0] < 0 or self.agent_pos[1] < 0 or self.agent_pos[0] == self.width or self.agent_pos[1] == self.height or self.agent_position in self.obstacles:
                # caso mova para um lugar impossível, desfazer o movimento
                self.last_action_worked = False
                self.agent_pos = current_pos
        elif action == "turn_right": # virar para a direita
            self.agent_direction.turn_right()
            self.last_action_worked = True
        elif action == "turn_left": # virar para a esquerda
            self.agent_direction.turn_left()
            self.last_action_worked = True

    @property
    def agent_position(self) -> tuple[int, int]:
        return tuple(self.agent_pos)

    def copy(self) -> Self:
        return Environment(self.width, self.height, self.agent_pos.copy(), self.agent_direction.copy(), self.dirt_positions.copy(), has_obstacles=self.has_obstacles, obstacles=self.obstacles.copy())
