class BmiCalculator:

    def get_user_inputs(self):
        self.weight = float(input("enter you weight (kg): "))
        self.height = float(input("enter you height (m): "))

    @property
    def calculate_bmi(self):

        return self.weight / (self.height**2)

    def get_bmi_result(self):
        bmi = self.calculate_bmi

        if bmi < 18.5:
            result = "Under Weight"

        elif bmi < 25:
            result = "Normal"

        elif bmi < 30:
            result = "Over Weight"

        elif bmi < 35:
            result = "Obese"

        else:
            result = "Extremely Obese"
        print(f"BMI: {bmi:.2f}")
        print(f"Result: {result}")


bmi = BmiCalculator()
bmi.get_user_inputs()
bmi.get_bmi_result()
