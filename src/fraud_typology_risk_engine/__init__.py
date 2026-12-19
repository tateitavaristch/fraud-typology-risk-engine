"""Motor de regras e score de risco explicável por tipologia de fraude."""

from .engine import Assessment, RiskEngine, RuleHit

__all__ = ["Assessment", "RiskEngine", "RuleHit"]
__version__ = "0.1.0"
