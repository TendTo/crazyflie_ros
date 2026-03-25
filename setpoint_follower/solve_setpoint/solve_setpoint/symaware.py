import numpy as np
import rclpy

from symaware.base import AwarenessVector, Agent, Component
from symaware.extra.ros.ros2 import RosAgentCoordinator, Drone, RosEnvironment

from .managers import Manager


class ManagerComponent(Manager, Component):
    def __init__(self, agent_id: int, async_loop_lock=None):
        super().__init__()
        Component.__init__(self, agent_id, async_loop_lock)

    def _compute(self, *args, **kwargs):
        pass

    def _update(self, *args, **kwargs):
        pass


def main():
    rclpy.init()

    agent_id = 1
    agent = Agent(agent_id, Drone(agent_id))
    agent.add_components(ManagerComponent(agent_id))
    agent.initialise_agent(AwarenessVector(1, np.zeros(0)), {agent_id: {}})
    RosAgentCoordinator(RosEnvironment(), agent).run(time_step=0.1)
