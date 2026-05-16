import os

class Input():

    @staticmethod
    async def user_data() -> tuple:
        try:
            first_name = input("Hello dear visitor, how can I call you?\n")
            user_job = input("\nWhat's your job to get an outcome from?\n")
            return first_name, user_job
        except EOFError:
            os.system("cls")
        except KeyboardInterrupt:
            os.system("cls")
            print("It was nice to see you!")