from agents.agent import Agent
from environment import Environment

class ModelAgent(Agent):
    def get_action(self, sensors: tuple[bool, bool]) -> str:
        if sensors[1]: # Se há sujeira, aspira
            return "suck"
        else: # Se não há sujeira...
            if self.state == 0: # estado 0 -> ir até uma parede -> estado 1
                if not sensors[0]: # se andar não funcionou -> estado 1
                    self.state = 1
                    return "turn_right"
                return "forward"
            elif self.state == 1: # estado 1 -> ir até um canto -> estado 2
                if not sensors[0]: # se andar não funcionou -> estado 2
                    self.state = 2
                    return "turn_right"
                return "forward"

            elif self.state == 2: # estado 2 -> andar até chegar no final da linha -> estado 3
                if not sensors[0]: # se andar não funcionou -> estado 3
                    self.state = 3
                    return "turn_right"
                return "forward"
            elif self.state == 3: # estado 3 -> andar para frente -> estado 4
                self.state = 4
                return "forward"
            elif self.state == 4: # estado 4 -> virar para a direita -> estado 5
                self.state = 5
                return "turn_right"

            elif self.state == 5: # estado 5 -> andar até chegar no começo da linha -> estado 6
                if not sensors[0]: # se andar não funcionou -> estado 6
                    self.state = 6
                    return "turn_left"
                return "forward"
            elif self.state == 6: # estado 6 -> andar para frente -> estado 7
                self.state = 7
                return "forward"
            elif self.state == 7: # estado 7 -> virar para a esquerda -> estado 2
                self.state = 2
                return "turn_left"

    def run(self, env: Environment, show: bool = True, tps: int = 5) -> tuple[int, Environment]:
        self.state = 0
        return super().run(env, show, tps)
