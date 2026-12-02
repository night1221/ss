class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def info(self):
        return f"{self.name} ({self.email})"


class Moder(User):
    def warn(self, user):
        return f"{self.name}, попереджує, {user.name}"

user = User("hui", "hto@gmail.com")
moder = Moder("lubomir", "lubomir@gmial.com")
print(moder.warn(user))