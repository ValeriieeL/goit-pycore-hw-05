
import re
from typing import Callable , Generator

def generator_numbers (text: str) -> Generator[float, None, None]:
    patern = r'\b\d+\.\d+\b|\b\d+\b'
    numbers = re.findall(patern, text)
    for r in numbers:
        yield float(r)

def sum_profit(text: str, func: Callable):
    incom = (func(text))
    return sum(incom)


text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")




    
