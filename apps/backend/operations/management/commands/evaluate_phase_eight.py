from .evaluate_phase_six import Command as BaseEvaluationCommand


class Command(BaseEvaluationCommand):
    help = "Evaluate Phase 8 exit gates."
    phase = 8
