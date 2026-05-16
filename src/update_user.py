import os
from functools import wraps

class decorators():

    @staticmethod
    def simplify_in(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                from main import app, SubFunctions
                sub = SubFunctions()
                await sub.counter(f"You're new income is up to {args[0]}")
                result = await func(*args, **kwargs)
                app.income.append(result)
                os.system("cls")
                await app.select_menu()
            except EOFError:
                pass
        return wrapper
    
    @staticmethod
    def simplify_out(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                from main import app, SubFunctions
                sub = SubFunctions()
                await sub.counter(f"You're new outcome is up to {args[0]}")
                result = await func(*args, **kwargs)
                app.outcome.append(result)
                os.system("cls")
                await app.select_menu()
            except EOFError:
                pass
        return wrapper

class Update():

    @staticmethod
    @decorators.simplify_out
    async def update_outcome(outcome: int | list[int]) -> int | list[int]:
        return outcome
    
    @staticmethod
    @decorators.simplify_in
    async def update_income(income: int) -> int:
        return income