from .segregation import SegregationAgent
from .monitoring import MonitoringAgent
from .prediction import PredictionAgent
from .optimization import OptimizationAgent
from .recovery import ResourceRecoveryAgent
from .incentives import IncentiveAgent

class DecisionAgent:
    """
    Central Controller that coordinates all other agents.
    Instantiates them once so they can be reused across API calls.
    """
    def __init__(self):
        self.segregation = SegregationAgent()
        self.monitoring = MonitoringAgent()
        self.prediction = PredictionAgent()
        self.optimization = OptimizationAgent()
        self.recovery = ResourceRecoveryAgent()
        self.incentives = IncentiveAgent()

# Global instance to be used by FastAPI routes
decision_agent = DecisionAgent()
