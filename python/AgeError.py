class AgeError(Exception):

    def __init__(self, message):
        self.message = message
        super().__init__(self.message)
    
    def __str__(self):
        return f'AgeError: {self.message}'

def validate_age(age):
    if age < 0:
        raise AgeError("Age cannot be negitive")
    elif age > 150:
        raise AgeError("Age seems unrealistic")


validate_age(-5)
