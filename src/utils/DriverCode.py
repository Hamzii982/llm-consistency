from enum import Enum


class DriverCode(Enum):
    START = '# Driver Code Starts'
    END = '# Driver Code Ends'

    def __str__(self):
        return str(self.value)
