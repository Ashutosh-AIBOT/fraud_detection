import os

from dashboard_core import ProjectConfig, run_project_app


import utils.transport
import utils.session
CONFIG = ProjectConfig(
    key="Project 06",
    title="Fraud Detection",
    subtitle="Transaction anomaly and fraud risk intelligence",
    icon="🕵️",
    domain="FinTech security and transaction monitoring",
    objective="Detect suspicious transactions using supervised and anomaly detection models.",
    business_value="Reduces financial leakage and improves fraud operations response speed.",
    prediction_label="Fraud Risk",
    highlights=[
        "Combines anomaly detection and predictive models for layered fraud defense.",
        "Supports high-throughput transaction scoring with batch prediction mode.",
        "Improves operational review focus by ranking suspicious activities.",
        "Uses benchmark visibility to guide model tradeoff decisions by risk teams.",
        "Delivers deployment-oriented UX aligned with fraud operations workflows.",
    ],
)


run_project_app(CONFIG, os.path.dirname(__file__))
