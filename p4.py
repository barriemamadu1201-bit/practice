class Person:
    def __init__(self, name, age: str,  manpower: int) -> None:
        self.name = name
        self.age = age
        self.manpower = manpower
man: Person = Person("Bob", age="18", manpower=100)
print(man.name)
print(man.age)
print(man.manpower)

