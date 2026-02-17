#1-mashq
def add(a, b):
    return a + b

print(type(add))     # <class 'function'>
add.label = "sum"    # funksiyaga ham atribut qo‘shsa bo‘ladi
print(add.label)

#2-mashq
class User:
    def __init__(self, username, age):
        self.username = username
        self.age = age

u = User("alim", 25)
print(u.username, u.age)

#3-mashq
class User:
    def __init__(self, username, age=18):
        self.username = username
        self.age = age

u1 = User("sara")
u2 = User("bek", 30)
print(u1.username, u1.age)  
print(u2.username, u2.age)

#4-mashq
class Counter:
    def __init__(self):
        self.value = 0

    def inc(self):
        self.value += 1

c = Counter()
c.inc()
c.inc()
print(c.value)  # 2
