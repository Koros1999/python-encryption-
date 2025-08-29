import base64
import subprocess
import sys
import marshal
import hashlib
import os
import random
import string
import psutil
import time
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
def wait(seconds):
    time.sleep(seconds)
wait(2)
print("Welcome To A Premium Encrypter.")
wait(1)


# Install missing dependencies
def install_dependency(lib_name):
    subprocess.check_call([sys.executable, "-m", "pip", "install", lib_name])

# Try importing required libraries and install them if not found
try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    import psutil
except ImportError:
    install_dependency("pycryptodome")
    install_dependency("psutil")
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    import psutil

# Anti-debugging: Check if a debugger is attached
def check_debugger():
    if sys.gettrace():
        print("Debugger detected! Exiting...")
        sys.exit(1)

# Check for suspicious processes
def check_suspicious_processes():
    suspicious = ["strace", "gdb", "ltrace", "frida"]
    for proc in psutil.process_iter(["name"]):
        if any(s in proc.info["name"].lower() for s in suspicious):
            print("Suspicious process detected! Exiting...")
            sys.exit(1)

# Detect if the script is being logged or output is redirected
def check_logging():
    if not sys.stdout.isatty():
        print("You cannot decrypt me!")
        sys.exit(1)

# AES encryption
def encrypt_content(content, key):
    cipher = AES.new(key.ljust(16, b'\0')[:16], AES.MODE_ECB)
    return cipher.encrypt(pad(content, AES.block_size))

# AES decryption
def decrypt_content(content, key):
    cipher = AES.new(key.ljust(16, b'\0')[:16], AES.MODE_ECB)
    return unpad(cipher.decrypt(content), AES.block_size)

# Ensure script integrity by verifying its hash
def verify_script_integrity():
    script_path = os.path.realpath(__file__)
    with open(script_path, "rb") as f:
        script_content = f.read()
    expected_hash = "EXPECTED_HASH_HERE"  # Replace with the hash of your final script
    if hashlib.sha256(script_content).hexdigest() != expected_hash:
        print("Script integrity compromised! Exiting...")
        sys.exit(1)

# Environment check
def check_execution_environment():
    if os.environ.get("SECURE_ENV") != "true":
        print("Unauthorized environment detected! Exiting...")
        sys.exit(1)

# Main script encryption and obfuscation

# Example usage

def process_script(input_path, output_path):
    print("Please Wait")
    wait(3)  # Wait for 5 seconds
    for round_num in range(1, 4):  # Loop for 3 times of encryption
        print(f"Starting Encryption {round_num}...")

        # Open the input file (either original or already encrypted in previous rounds)
        with open(input_path if round_num == 1 else output_path, "r") as f:
            script_content = f.read()

        # Append 1000 lines of #encrypt_by_bilal and #Bilal_Is_The_King to the original script
        bilal_lines = "".join(["#encrypt_by_bilal" for _ in range(500)])
        bilals_lines = "\n".join(["#Bilal_Is_The_King" for _ in range(500)])
        script_content += "\n" + bilal_lines + bilals_lines

        # Base64 encode the script content
        encoded_content = base64.b64encode(script_content.encode())

        # Encryption keys
        keys = [
            b"Bilal_S3cr3t", b"Encr1pt_P0wer", b"Hard3r_K3y",
            b"Key_Obfuscat3", b"Rnd_Str0ng_K3y", b"Top_S3cur3"
        ]

        # Encrypt the content multiple times using the keys
        for key in keys:
            encoded_content = encrypt_content(encoded_content, key)

        # Apply additional encoding layers
        encoded_content = base64.b64encode(encoded_content)
        encoded_content = base64.b64encode(encoded_content)

        obfuscation_key = b"No_Decrypt_P0ssible"
        obfuscated_keys = [base64.b64encode(encrypt_content(key, obfuscation_key)) for key in keys]

        # Generate randomized variable and function names
        encrypted_var = ''.join(random.choices(string.ascii_letters, k=8))
        key_var = ''.join(random.choices(string.ascii_letters, k=8))
        resolve_func = ''.join(random.choices(string.ascii_letters, k=8))
        decrypt_func = ''.join(random.choices(string.ascii_letters, k=8))
        execute_func = ''.join(random.choices(string.ascii_letters, k=8))

        # Write the encrypted and obfuscated script
        with open(output_path, "w") as f:
            f.write(f"""
import base64
import subprocess
import sys
import marshal
import hashlib
import os
import psutil


def {resolve_func}(lib):
    subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import unpad
except ImportError:
    {resolve_func}("pycryptodome")
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import unpad

def check_debugger():
    if sys.gettrace():
        print("Debugger detected! Exiting...")
        sys.exit(1)

def check_suspicious_processes():
    suspicious = ["strace", "gdb", "ltrace", "frida"]
    for proc in psutil.process_iter(["name"]):
        if any(s in proc.info["name"].lower() for s in suspicious):
            print("Suspicious process detected! Exiting...")
            sys.exit(1)

def check_logging():
    if not sys.stdout.isatty():
        print("You cannot decrypt me!")
        sys.exit(1)

check_debugger()
check_suspicious_processes()
check_logging()

def {decrypt_func}(data, key):
    cipher = AES.new(key.ljust(16, b'\\0')[:16], AES.MODE_ECB)
    return unpad(cipher.decrypt(data), AES.block_size)

{key_var} = {obfuscated_keys}
youcant = b"No_Decrypt_P0ssible"

def resolve_key(data, youcant):
    cipher = AES.new(youcant.ljust(16, b'\\0')[:16], AES.MODE_ECB)
    return unpad(cipher.decrypt(base64.b64decode(data)), AES.block_size)

kk = [resolve_key(k, youcant) for k in {key_var}]

{encrypted_var} = {repr(encoded_content.decode())}

data = base64.b64decode({encrypted_var})
data = base64.b64decode(data)

for key in reversed(kk):
    data = {decrypt_func}(data, key)

hehehe = base64.b64decode(data).decode()

xdd = compile(hehehe, '<string>', 'exec')

def {execute_func}(code_object):
    try:
        exec(marshal.loads(code_object), globals())
    except Exception as e:
        print("Execution error:", e)

{execute_func}(marshal.dumps(xdd))
            """)

        print(f"Encryption {round_num} done.")
        input_path = output_path  # For the next round, use the newly encrypted file

# Input file and output file paths
input_file = input("Enter the script file name to encrypt (same directory): ").strip()
output_file = input_file.split(".")[0] + ".enc.py"

process_script(input_file, output_file)

print(f"Encrypted and obfuscated script saved as {output_file}")
