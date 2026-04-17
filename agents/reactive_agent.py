import random

from agents.agent import Agent

class ReactiveAgent(Agent):
    def get_action(self, sensors: tuple[bool, bool]) -> str:
        if sensors[1]: # Se há sujeira, aspira
            return "suck"
        else: # Se não há sujeira...
            if not sensors[0]: # Caso não tenha se movido no último turno, virar para a direita
                return "turn_right"
            # Caso tenha...
            n = random.random()
            if n < 0.7: # 70% de chance de andar para frente
                return "forward"
            elif n < 0.85: # 15% de chance de virar para a direita
                return "turn_right"
            else: # 15% de chance de virar para a esquerda
                return "turn_left"
