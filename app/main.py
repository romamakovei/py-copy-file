import os


def copy_file(command: str) -> None:
    if isinstance(command, str) and command:
        command = command.split(" ")
        if len(command) == 3 and command[0] == "cp":
            if command[1] == command[2]:
                pass
            elif os.path.exists(command[1]):
                with (
                    open(command[1], "r") as file_1,
                    open(command[2], "w") as file_2,
                ):
                    file_2.write(file_1.read())
