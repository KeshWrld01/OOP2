class string():
    def __init__(self):
        self.str1 = ""
    def get_String(self):
        self.str1 = input("Enter a string: ")
    def print_String(self):
        print("result is ", self.str1.upper())
obj1 = string()
obj1.get_String()
obj1.print_String()