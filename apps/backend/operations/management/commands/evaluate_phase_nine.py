from .evaluate_phase_six import Command as BaseEvaluationCommand


class Command(BaseEvaluationCommand):
    help = "Evaluate Phase 9 exit gates."
    phase = 9
