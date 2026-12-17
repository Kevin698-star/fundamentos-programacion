class Tape(object):

    blank_symbol = " "

    def __init__(self, tape_string=""):
        self.__tape = dict(enumerate(tape_string))

    def __str__(self):
        if not self.__tape:
            return ""

        s = ""
        min_used_index = min(self.__tape.keys())
        max_used_index = max(self.__tape.keys())

        for i in range(min_used_index, max_used_index + 1):
            s += self.__tape.get(i, Tape.blank_symbol)

        return s

    def __getitem__(self, index):
        if index in self.__tape:
            return self.__tape[index]
        else:
            return Tape.blank_symbol

    def __setitem__(self, pos, char):
        self.__tape[pos] = char


class TwoTapeTuringMachine(object):

    def __init__(self,
                 tape1="",
                 tape2="",
                 blank_symbol=" ",
                 initial_state="",
                 final_states=None,
                 transition_function=None):

        self.__tape1 = Tape(tape1)
        self.__tape2 = Tape(tape2)

        self.__head_position1 = 0
        self.__head_position2 = 0

        self.__blank_symbol = blank_symbol
        self.__current_state = initial_state

        if transition_function is None:
            self.__transition_function = {}
        else:
            self.__transition_function = transition_function

        if final_states is None:
            self.__final_states = set()
        else:
            self.__final_states = set(final_states)

    def get_tapes(self):
        return (
            "Cinta 1: " + str(self.__tape1) + "\n" +
            "Cinta 2: " + str(self.__tape2)
        )

    def step(self):

        char1 = self.__tape1[self.__head_position1]
        char2 = self.__tape2[self.__head_position2]

        x = (self.__current_state, char1, char2)

        if x in self.__transition_function:

            y = self.__transition_function[x]

            # Estado nuevo
            self.__current_state = y[0]

            # Escribir en cintas
            self.__tape1[self.__head_position1] = y[1]
            self.__tape2[self.__head_position2] = y[2]

            # Movimiento cinta 1
            if y[3] == "R":
                self.__head_position1 += 1
            elif y[3] == "L":
                self.__head_position1 -= 1

            # Movimiento cinta 2
            if y[4] == "R":
                self.__head_position2 += 1
            elif y[4] == "L":
                self.__head_position2 -= 1

    def final(self):
        return self.__current_state in self.__final_states


# -----------------------------
# Máquina de Turing de 2 cintas
# -----------------------------

transition_function = {

    # Leer K y escribir N
    ("init", "k", " "): ("q1", "k", "n", "R", "R"),

    # Leer E y escribir I
    ("q1", "e", " "): ("q2", "e", "i", "R", "R"),

    # Leer V y escribir V
    ("q2", "v", " "): ("q3", "v", "v", "R", "R"),

    # Leer I y escribir E
    ("q3", "i", " "): ("q4", "i", "e", "R", "R"),

    # Leer N y escribir K
    ("q4", "n", " "): ("final", "n", "k", "N", "N"),
}

final_states = {"final"}


t = TwoTapeTuringMachine(
    tape1="kevin",
    tape2="     ",
    initial_state="init",
    final_states=final_states,
    transition_function=transition_function
)

print("Estado inicial:")
print(t.get_tapes())

while not t.final():
    t.step()

print("\nResultado final:")
print(t.get_tapes())