from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

ITERATIONS = 100000
SALT_SIZE = 16
IV_SIZE = 16
HASH_SIZE = 32


def derive_key(password, salt):
    return PBKDF2(password.encode(), salt, dkLen=32, count=ITERATIONS)


def encrypt_image(data, password):

    salt = get_random_bytes(SALT_SIZE)
    key = derive_key(password, salt)
    iv = get_random_bytes(IV_SIZE)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    encrypted_data = cipher.encrypt(pad(data, AES.block_size))

    integrity_hash = SHA256.new(encrypted_data).digest()

    return salt + iv + integrity_hash + encrypted_data


def decrypt_image(data, password):

    salt = data[:SALT_SIZE]
    iv = data[SALT_SIZE:SALT_SIZE + IV_SIZE]
    stored_hash = data[SALT_SIZE + IV_SIZE:SALT_SIZE + IV_SIZE + HASH_SIZE]
    encrypted_data = data[SALT_SIZE + IV_SIZE + HASH_SIZE:]

    # Verify file integrity
    calculated_hash = SHA256.new(encrypted_data).digest()

    if calculated_hash != stored_hash:
        raise Exception("File integrity compromised!")

    key = derive_key(password, salt)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    decrypted_data = cipher.decrypt(encrypted_data)

    return unpad(decrypted_data, AES.block_size)