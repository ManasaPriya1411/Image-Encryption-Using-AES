# test_install.py
# Checks whether required libraries for the project are installed correctly

def test_crypto():
    try:
        from Crypto.Cipher import AES
        from Crypto.Util.Padding import pad, unpad
        from Crypto.Random import get_random_bytes
        print("✅ AES encryption library (pycryptodome) working properly")
    except Exception as e:
        print("❌ Crypto library problem")
        print("Install using: pip install pycryptodome")
        print("Error:", e)


def test_pillow():
    try:
        from PIL import Image, ImageTk
        print("✅ Pillow image library working properly")
    except Exception as e:
        print("❌ Pillow library problem")
        print("Install using: pip install pillow==10.3.0")
        print("Error:", e)


def test_tkinter():
    try:
        import tkinter
        print("✅ Tkinter GUI library working properly")
    except Exception as e:
        print("❌ Tkinter problem")
        print("Reinstall Python with Tcl/Tk support")
        print("Error:", e)


if __name__ == "__main__":
    print("\n--- Checking Project Dependencies ---\n")
    test_crypto()
    test_pillow()
    test_tkinter()
    print("\n-------------------------------------\n")
