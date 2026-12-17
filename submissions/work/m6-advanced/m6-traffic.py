from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        members = list(type(self))
        return members[(members.index(self) + 1) % len(members)]

    @property
    def seconds(self):
        return {"red": 30, "green": 25, "amber": 5}[self.value]


light = Light.RED
for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()