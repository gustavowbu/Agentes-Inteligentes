from environment import Environment
from agents.reactive_agent import ReactiveAgent
from agents.model_agent import ModelAgent

env = Environment(has_obstacles=True)
#agent = ReactiveAgent()
agent = ModelAgent()

agent.run(env, tps=5)
