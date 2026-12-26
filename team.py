from dataclasses import dataclass
from typing import Dict, List

@dataclass
class AgentReport:
    name: str
    status: str
    message: str

class ResearchAgent:
    name = "Research Agent"
    def run(self, signals: Dict[str, dict]) -> AgentReport:
        candidates = [s for s in signals.values() if s["signal"] != "NEUTRE"]
        return AgentReport(self.name, "Analyse", f"{len(candidates)} signal(aux) non neutres détectés. À vérifier, aucun signal n'est une certitude.")

class QuantAgent:
    name = "Quant Agent"
    def run(self, history) -> AgentReport:
        return AgentReport(self.name, "Test", f"Historique disponible : {len(history)} lignes. Les tests historiques ne prédisent pas les résultats futurs.")

class SkepticAgent:
    name = "Skeptic Agent"
    def run(self, signals: Dict[str, dict]) -> AgentReport:
        return AgentReport(self.name, "Contrôle", "Vérifier qualité des données, liquidité, frais, slippage et biais avant toute conclusion.")

class CoachAgent:
    name = "Coach Agent"
    def run(self, trades) -> AgentReport:
        return AgentReport(self.name, "Suivi", f"{len(trades)} opération(s) simulée(s) enregistrée(s). Améliorations à valider sur un nouvel échantillon.")

class RiskWall:
    name = "Risk Wall"
    def run(self, equity: float, daily_pnl: float, proposed_risk: float, daily_loss_limit: float) -> AgentReport:
        if proposed_risk > equity * 0.005:
            return AgentReport(self.name, "BLOQUÉ", "Risque proposé supérieur à 0,5 % du portefeuille.")
        if daily_pnl <= -equity * daily_loss_limit:
            return AgentReport(self.name, "BLOQUÉ", "Limite de perte quotidienne atteinte.")
        return AgentReport(self.name, "OK simulation", "Contrôles de risque préliminaires validés. Cela n'autorise que la simulation.")

class LeadAgent:
    name = "Lead Agent"
    def run(self, reports: List[AgentReport]) -> AgentReport:
        blocked = any(r.status == "BLOQUÉ" for r in reports)
        return AgentReport(self.name, "Décision", "Suspendre les nouvelles simulations." if blocked else "Présenter les analyses; aucune transaction réelle n'est possible.")
