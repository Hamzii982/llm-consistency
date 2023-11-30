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
            as_string = 'incorrect [expected: ' + self.expected_output + ', actual: ' + self.actual_output + \
                        ' for the input: ' + self.test_input + ']'
            if self.explanation != '':
                as_string += ' due to: ' + self.explanation
            return as_string
