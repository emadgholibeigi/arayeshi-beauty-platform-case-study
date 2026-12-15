from .evaluate_phase_six import Command as BaseEvaluationCommand


class Command(BaseEvaluationCommand):
    help = "Evaluate Phase 7 exit gates."
    phase = 7
