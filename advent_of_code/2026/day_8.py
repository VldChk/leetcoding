from __future__ import annotations
from math import isqrt


class PasswordUtils:
    def __init__(self, seed: str, password_length: int, password_start: int):
        self.seed = seed
        self.password_length = password_length
        self.password_start = password_start
        self.desired_length = password_length + password_start - len(seed)

        # self.password_length_with_no_offset = self.total_length - len(seed)
        self.max_cycles = (isqrt(8 * (self.desired_length)) + 1) // 2

        # self.cycle_of_password_start = (isqrt(8 * (self.password_length_with_no_offset)) + 1) // 2
        self.generate_password()

    def generate_password(self) -> None:
        password = self.seed
        cycle = 0
        while len(password) < 2 * self.max_cycles:
            for i in range(2 * cycle, cycle - 1, -1):
                password += password[i]
                # total_length += 1
            cycle += 1
            # password = password[1:]
        self.password = password

    def derive_password(self) -> str:
        res = ""
        # Calculate the total length of the generated password and determine the cycle in which the password starts.
        self.total_length_of_generated_pwd = len(seed) + (
            self.max_cycles * (self.max_cycles + 1) // 2
        )

        # very lazy idea. I know from input data that my length < number of cycles
        # Therefore I can guarantee that password is either fully contained within the last cycle or split across the last two cycles
        self.length_before_last_cycle = (
            len(seed) + (self.max_cycles * (self.max_cycles - 1) // 2) + 1
        )

        # if password starts after the length before the last cycle, it is in the last cycle
        if self.password_start >= self.length_before_last_cycle:
            password_offset_in_last_cycle = self.password_start - self.length_before_last_cycle
            # minus one everywhere because of 0-based indexing
            # code gets autoformatted and now readibility is kinda sucks
            t = self.password[
                (2 * self.max_cycles - password_offset_in_last_cycle - self.password_length)
                - 1 : (2 * self.max_cycles - password_offset_in_last_cycle)
                - 1
            ]
            res += t[::-1]
        else:
            password_offset_in_prev_cycle = self.length_before_last_cycle - password_start
            t = self.password[
                (self.max_cycles - 1)
                - 1 : (self.max_cycles - 1 + password_offset_in_prev_cycle)
                - 1
            ]
            remains = self.password_length - password_offset_in_prev_cycle
            res += t[::-1]
            t = self.password[(2 * self.max_cycles - remains) - 1 : (2 * self.max_cycles) - 1]
            res += t[::-1]

        return res


if __name__ == "__main__":
    with open("day8.input", "r") as f:
        data = [x.strip() for x in f.read().strip().split("\n")]

    seed = data[0].split(": ")[1]
    password_start = int(data[1].split(": ")[1])
    password_length = int(data[2].split(": ")[1])

    password_utils = PasswordUtils(seed, password_length, password_start)
    derived_password_part_one = password_utils.derive_password()

    password_start += 100000000000000
    password_utils = PasswordUtils(seed, password_length, password_start)
    derived_password_part_two = password_utils.derive_password()

    with open("day8.output", "w") as f:
        f.write(derived_password_part_one)
        f.write("\n" + derived_password_part_two)
