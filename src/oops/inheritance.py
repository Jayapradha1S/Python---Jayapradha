#multiple inheritance
class Father:

    def drive(self):
        print("Father drives")

class Mother:

    def drive(self):
        print("Mother cooks")

class Child(Mother,Father):
    pass

c = Child()

c.drive()
