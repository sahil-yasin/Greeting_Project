# Now today going to use the __name__ built-in Variable 
# It allows the program to act a script as well as module 
# mymodule.py
def greet(name):
    """Prints a personalized greeting."""
    print(f"Hello, {name}!")
    print(f"Module name is: {__name__}")#So that you can check that wheather in main or imported program

if __name__ == "__main__":
    # This runs only when executing this file directly
    greet("Sahil")
