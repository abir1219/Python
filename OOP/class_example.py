class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email
    
    def greet(self):
        print(f"Name: {self.name}, Email: {self.email}")


obj = User('Abir','abir@gmail.com')
obj.greet()