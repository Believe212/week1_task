class Person:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.address = ""

    # Setter methods
    def set_name(self, name):
        self.name = name

    def set_age(self, age):
        self.age = age

    def set_address(self, address):
        self.address = address

    # Getter methods
    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_address(self):
        return self.address

    # String representation method
    def get_person_info(self):
        return f"Name: {self.name}\nAge: {self.age}\nAddress: {self.address}"


# Create an instance of Person
person = Person()

# Set values
person.set_name("Believe Nosakhare")
person.set_age(28)
person.set_address("Benin City, Edo State, Nigeria")

# Get and display values
print("Name:", person.get_name())
print("Age:", person.get_age())
print("Address:", person.get_address())

print("\nPerson Information:")
print(person.get_person_info())