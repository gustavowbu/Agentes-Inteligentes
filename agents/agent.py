import time

from environment import Environment

class Agent():
    def get_sensors(self, env: Environment) -> tuple[bool, bool]:
        """ Retorna os sensores do agente para aquele ambiente.

        Sensores:
          - última ação funcionou
          - há sujeira
        """

        sensors = (env.last_action_worked, False)
        if env.agent_position in env.dirt_positions:
            sensors = (env.last_action_worked, True)

        return sensors

    def get_action(self, sensors: tuple[bool, bool]) -> str:
        """ Método implementado pelas subclasses. """

    def run(self, env: Environment, show: bool = True, tps: int = 5) -> tuple[int, Environment]:
        """ Executa o agente no ambiente passado. """

        env = env.copy()

        steps = 0

        if show:
            print(env)
        else:
            tps = None

        while len(env.dirt_positions) != 0 and steps < 1000:
            sensors = self.get_sensors(env)
            action = self.get_action(sensors)
            env.act(action)
            steps += 1

            if not tps is None:
                time.sleep(1 / tps)

            if show:
                print(env)

        return steps, env

    def evaluate(self, metric: int = 1, env: Environment = None, include_obstacles: bool = False):
        """ Executa o agente e o avalia mil vezes e retorna a média das suas avaliações. """

        fixed_env = not env is None # Se um ambiente for passado, ambiente fixo, senão, ambiente muda.

        rewards_list = []
        if metric == 1: # Medida 1: +1 por sujeira limpa
            for i in range(1000):
                if not fixed_env:
                    env = Environment(has_obstacles=include_obstacles)

                steps, end_env = self.run(env, show=False)

                rewards = len(env.dirt_positions) - len(end_env.dirt_positions)
                rewards_list.append(rewards)

        elif metric == 2: # Medida 2: +1 por sujeira limpa, -1 por passo
            for i in range(1000):
                if not fixed_env:
                    env = Environment(has_obstacles=include_obstacles)

                steps, end_env = self.run(env, show=False)

                rewards = len(env.dirt_positions) - len(end_env.dirt_positions)
                rewards -= steps
                rewards_list.append(rewards)

        rewards = 0
        for r in rewards_list:
            rewards += r
        rewards /= len(rewards_list)

        return rewards
