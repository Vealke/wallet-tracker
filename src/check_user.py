import os
import numpy as np

class User_info():

    async def check_user_func(self) -> None:
        from main import app

        mid_value = np.subtract(app.outcome[-1], app.income[-1])
        if mid_value < 0:
            mid_value = "you're broken"

        response = f"""
╔══════════════════════════════════╗
📉      Outcome Difference:
            {app.outcome[0]} → {app.outcome[-1]}
╚══════════════════════════════════╝
╔══════════════════════════════════╗
📈      Income Difference:
            {app.income[0]} → {app.income[-1]}
╚══════════════════════════════════╝
╔══════════════════════════════════╗
💵      Balance Difference:
              {mid_value}
╚══════════════════════════════════╝"""

        print(response)
        user = input('\nTo leave use "back".\n')
        if user != "back":
            os.system("cls")
            await self.check_user_func()
        else:
            os.system("cls")
            await app.select_menu()