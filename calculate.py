import math

def calculate(a, b, type='sum'):
    match type:
        case 'sun':
            return a+b
        case 'diff':
            return a-b
        case 'mul':
            return a*b
        case 'div':
            return a/b
        case '_':
            return None