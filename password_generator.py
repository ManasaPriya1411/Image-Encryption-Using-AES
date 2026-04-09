import random
import string

class PasswordGenerator:

    def generate_password(self, length=16):
        upper = string.ascii_uppercase
        lower = string.ascii_lowercase
        digits = string.digits
        special = "!@#$%^&*()_+-=[]{};:,.<>/?"

        all_chars = upper + lower + digits + special

        # must contain at least one of each
        password = [
            random.choice(upper),
            random.choice(lower),
            random.choice(digits),
            random.choice(special)
        ]

        password += random.choices(all_chars, k=length-4)
        random.shuffle(password)

        return "".join(password)
