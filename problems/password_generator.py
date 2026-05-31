# modules and global variables
import random
import string
from abc import ABC, abstractmethod


# create password generator abstract class
class PasswordGeneratorAbstract(ABC):
    @abstractmethod
    def generate_password(self, length=8):
        pass


# create numeric password generator
class NumericPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.digits

    def generate_password(self, length: int = 8) -> str:
        result = ""
        for _ in range(length):
            result += random.choice(self.letters)
        return str(result)


# create letters password generator
class LettersPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters

    def generate_password(self, length: int = 8) -> str:

        return "".join(str(random.choice(self.letters)) for _ in range(length))


# create mixed password genrator
class MixedPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters + string.digits

    def generate_password(self, length: int = 8) -> str:
        return "".join(str(random.choice(self.letters)) for _ in range(length))


# run the application
generator = MixedPasswordGenerator()
print(generator.generate_password(15))
