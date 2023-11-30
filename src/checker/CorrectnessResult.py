from src.checker.CorrectnessStatus import CorrectnessStatus


class CorrectnessResult:

    def __init__(self, status: CorrectnessStatus, expected_output='', actual_output='', test_input='', explanation=''):
        self.status = status
        self.expected_output = expected_output
        self.actual_output = actual_output
        self.test_input = test_input
        self.explanation = explanation

    def __str__(self):
        if self.status is CorrectnessStatus.CORRECT:
            return 'correct'
        else:
            return 'incorrect'
