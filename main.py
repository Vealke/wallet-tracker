import os

import numpy as np
from tqdm import tqdm
import asyncio

from src.user_input import Input
from src.update_user import Update
from src.check_user import User_info

response = """✨ Please choose an option below by selecting the number (1-3):

╔══════════════════════════════════╗
🌟      1. Update Outcome
  Modify or adjust outcome details
╚══════════════════════════════════╝

╔══════════════════════════════════╗
💰      2. Update Income
  Modify or adjust income details
╚══════════════════════════════════╝

╔══════════════════════════════════╗
📊      3. Check Difference
  Compare check and income values
╚══════════════════════════════════╝

‼️To leave you can use "ctrl+c"
"""

class HandleExceptions():

    def __init__(self, venv):
        self.venv = venv
        self.value_error = "\nPlease enter the number only..."
    
    def __repr__(self) -> str:
        return f"{self.venv}; _SEND_ERROR: {self.value_error}"

    async def handle_error(self) -> None:
        print(self.value_error)
        await asyncio.sleep(2)
        os.system("cls")
        await self.venv.select_menu()


class SubFunctions():

    @staticmethod
    async def counter(description: str | None = None) -> None:
        for _ in tqdm(range(5), desc=description):
            await asyncio.sleep(1)
        os.system("cls")

    @staticmethod
    async def selecting(user_input: int) -> None:

        update = Update()
        info = User_info()

        match user_input:
            case 1:
                user = int(input("\nwhat's your new outcome?\n"))
                await update.update_outcome(user)
            case 2:
                user = int(input("\nwhat's your new income?\n"))
                await update.update_income(user)
            case 3:
                if len(app.outcome) < 2 or len(app.income) < 2:
                    os.system("cls")
                    await app.select_menu()
                else:
                    print("PASSED")
                    os.system("cls")
                    await info.check_user_func()

class App():

    def __init__(self):
        self.outcome: list[int] = []
        self.income: list[int] = []
        self.average: int = 0
        self.count: int = 0
        self.first_name: str = None
        self.job: str = None

    async def main(self) -> None:
            
            start = Input()
            try:
                name, job = await start.user_data()
                self.first_name: str = name
                self.job: str = job
                os.system("cls")
                await self.select_menu()
            except TypeError:
                pass
    
    async def select_menu(self) -> None:
            
            sub_f = SubFunctions()
            handle = HandleExceptions(self)
            
            if len(self.outcome) >= 3:
                value = round(np.mean(self.outcome), 2)
                self.average = value

            print(f"{response}")
            try:
                selected = int(input())
                await sub_f.selecting(selected)
            except ValueError:
                await handle.handle_error()
            except EOFError:
                pass

app = App()
async def _start():
    await app.main()

if __name__ == "__main__":
    try:
        asyncio.run(_start())
    except KeyboardInterrupt:
        os.system("cls")
        print("Sayonara brother!")