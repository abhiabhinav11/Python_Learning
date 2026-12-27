#many forms

# 1. Method Overriding (Runtime Polymorphism)

# Method overriding happens when a child class defines a method with the exact same name 
# and parameters as a method in its parent class. When called on a child object, the child's version replaces (overrides) 
# the parent's behavior.
# • Requires inheritance. A parent-child class relationship is mandatory.
# • Resolved at runtime. Python determines which version to execute based on the object calling it

class Animal:
    def speak(self):
        return "Animal makes a sound"

class Dog(Animal):
    # Overrides the parent's speak() method
    def speak(self):
        return "Dog barks"

generic_animal = Animal()
dog = Dog()

print(generic_animal.speak())  # Output: Animal makes a sound
print(dog.speak())             # Output: Dog barks


# 2. Method Overloading (Compile-Time Concept)

# In languages like Java or C++, method overloading lets you define multiple methods with the same name in the same class, 
# differentiated by their parameter count or types. Python does not natively support traditional method overloading—if
#  you define two methods with the same name in one class, the second one simply overwrites the first.
# Instead, Python simulates overloading inside a single method using default arguments, *args, or **kwargs:

class Calculator:
    # Simulating overloading with default arguments
    def add(self, a, b, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(2, 3))     # Output: 5
print(calc.add(2, 3, 4))  # Output: 9