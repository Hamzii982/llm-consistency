from src.checker.CorrectnessStatus import CorrectnessStatus


class CorrectnessResult:

    def __init__(self, status: CorrectnessStatus, expected_output='', actual_output='', test_input_path='',
                 explanation=''):
        self.status = status
        if self.status is CorrectnessStatus.INCORRECT:
            self.expected_output = expected_output
            self.actual_output = actual_output
            with open(test_input_path, 'r') as test_input_file:
                self.test_inputs = test_input_file.read()
            self.test_input_path = test_input_path
        self.explanation = explanation

    def __str__(self):
        if self.status is CorrectnessStatus.CORRECT:
            as_string = 'correct'
            if self.explanation != '':
                as_string += ' ' + self.explanation
            return as_string
        else:
            as_string = 'incorrect: expected: [' + self.expected_output + '], actual: [' + self.actual_output + \
                        '] for the inputs: ' + self.test_inputs
            if self.explanation != '':
                as_string += ' due to: ' + self.explanation
            return as_string
