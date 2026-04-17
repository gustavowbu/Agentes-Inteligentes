from environment import Environment
from agents.reactive_agent import ReactiveAgent
from agents.model_agent import ModelAgent



for i in range(2):
    print(["Sem obstáculos:", "Com obstáculos:"][i])
    print()
    has_obstacles = [False, True][i]


    print("  Ambientes aleatórios:")
    print()


    agent = ReactiveAgent()
    avg_rewards_1 = agent.evaluate(metric=1, include_obstacles=has_obstacles)
    avg_rewards_2 = agent.evaluate(metric=2, include_obstacles=has_obstacles)
    print("    Agente Reativo - Média dos prêmios:")
    print("      Métrica 1:", avg_rewards_1)
    print("      Métrica 2:", avg_rewards_2)
    print()


    agent = ModelAgent()
    avg_rewards_1 = agent.evaluate(metric=1, include_obstacles=has_obstacles)
    avg_rewards_2 = agent.evaluate(metric=2, include_obstacles=has_obstacles)
    print("    Agente com Modelo - Média dos prêmios:")
    print("      Métrica 1:", avg_rewards_1)
    print("      Métrica 2:", avg_rewards_2)
    print()




    print("  Ambientes fixos:")
    print()


    env_1 = Environment(has_obstacles=has_obstacles)
    env_2 = Environment(has_obstacles=has_obstacles)
    env_3 = Environment(has_obstacles=has_obstacles)


    agent = ReactiveAgent()
    print("    Agente Reativo - Média dos prêmios:")

    avg_rewards_1 = agent.evaluate(metric=1, env=env_1)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_1)
    print("      Ambiente 1:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    avg_rewards_1 = agent.evaluate(metric=1, env=env_2)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_2)
    print("      Ambiente 2:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    avg_rewards_1 = agent.evaluate(metric=1, env=env_3)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_3)
    print("      Ambiente 3:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    print()


    agent = ModelAgent()
    print("    Agente com Modelo - Média dos prêmios:")

    avg_rewards_1 = agent.evaluate(metric=1, env=env_1)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_1)
    print("      Ambiente 1:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    avg_rewards_1 = agent.evaluate(metric=1, env=env_2)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_2)
    print("      Ambiente 2:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    avg_rewards_1 = agent.evaluate(metric=1, env=env_3)
    avg_rewards_2 = agent.evaluate(metric=2, env=env_3)
    print("      Ambiente 3:")
    print("        Métrica 1:", avg_rewards_1)
    print("        Métrica 2:", avg_rewards_2)

    print()
