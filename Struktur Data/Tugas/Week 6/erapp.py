"""
File: erapp.py

Aplikasi terminal untuk penjadwalan pasien di emergency room
berdasarkan studi kasus "An Emergency Room Scheduler".
"""

from model import ERModel, Patient, Condition


class ERView:
    """View class untuk aplikasi emergency room scheduler."""

    def __init__(self, model):
        self.model = model

    def run(self):
        """Menu-driven command loop."""
        menu = (
            "Main menu\n"
            " 1 Schedule a patient\n"
            " 2 Treat the next patient\n"
            " 3 Treat all patients\n"
            " 4 Exit the program\n"
        )

        while True:
            command = self.getCommand(4, menu)

            if command == 1:
                self.schedule()
            elif command == 2:
                self.treatNext()
            elif command == 3:
                self.treatAll()
            else:
                break

    def treatNext(self):
        """Treats one patient if available."""
        if self.model.isEmpty():
            print("No patients available to treat.")
        else:
            patient = self.model.treatNext()
            print(patient, "is being treated.")

    def treatAll(self):
        """Treats all remaining patients in priority order."""
        if self.model.isEmpty():
            print("No patients available to treat.")
        else:
            while not self.model.isEmpty():
                self.treatNext()
            print("No patients available to treat.")

    def schedule(self):
        """Obtains patient info and adds the patient to the scheduler."""
        while True:
            name = input("\nEnter the patient's name: ").strip()
            if name:
                break
            print("Patient name cannot be empty.")

        condition = self.getCondition()
        patient = Patient(name, condition)
        self.model.schedule(patient)
        print(name, "is added to the", condition, "list.\n")

    def getCondition(self):
        """Obtains the patient's condition."""
        menu = (
            "Patient's condition:\n"
            " 1 Critical\n"
            " 2 Serious\n"
            " 3 Fair\n"
        )
        number = self.getCommand(3, menu)
        return Condition(number)

    def getCommand(self, high, menu):
        """Obtains and returns a validated command number."""
        prompt = "Enter a number [1-" + str(high) + "]: "
        command_range = [str(number) for number in range(1, high + 1)]
        error = "Error, number must be 1 to " + str(high)

        while True:
            print(menu)
            command = input(prompt).strip()
            if command in command_range:
                return int(command)
            print(error)


def main():
    model = ERModel()
    view = ERView(model)
    view.run()


if __name__ == "__main__":
    main()
