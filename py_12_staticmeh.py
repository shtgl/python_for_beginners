class Employee:
  # CLASS ATTRIBUTE OR VARIABLE
  class_variable = None

  # CONSTRUCTOR
  def __init__(self, name, position):
    # INSTANCE ATTRIBUTE OR VARIABLE
    self.name = name
    self.position = position

  # INSTANCE METHDO
  def get_info(self):
    return f"{self.name} = {self.position}"
  
  @staticmethod
  def is_valid_position(position):
    valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
    return position in valid_positions

employee1 = Employee("Eugune", "Manager")
employee2 = Employee("Squidword", "Cashier")
employee3 = Employee("Spongebob", "Cook")

# We don't need to create an object of employee to access static methods
print(Employee.is_valid_position("Rocket Scientist"))

# We need to create an object of employee 1 to access instance methods
print(employee1.get_info())