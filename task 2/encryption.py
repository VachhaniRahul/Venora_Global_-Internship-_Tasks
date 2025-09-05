import os
import sys

def caesar_encrypt(text, shift):
    out = []
    for ch in text:
        # only shift letters (preserve case), leave others
        if 'a' <= ch <= 'z':
            out.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            out.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        else:
            out.append(ch)
    return ''.join(out)

def caesar_decrypt(text, shift):
    # decrypt by shifting backwards
    return caesar_encrypt(text, (-shift) % 26)

def make_key_from_pass(passphrase):
   
    if not passphrase:
        return [0]
    key = [ord(c) % 256 for c in passphrase]
    return key

def xor_bytes(data_bytes, key):
    out = bytearray()
    klen = len(key)
    for i, b in enumerate(data_bytes):
        out.append(b ^ key[i % klen])
    return bytes(out)

def encrypt_file_caesar(filepath, shift):
    if not os.path.exists(filepath):
        print("File does not exist:", filepath)
        return False
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        txt = f.read()
    enc = caesar_encrypt(txt, shift)
    outname = filepath + ".enc"
    with open(outname, "w", encoding="utf-8") as f:
        f.write(enc)
    print("Encrypted (caesar) saved to:", outname)
    return True

def decrypt_file_caesar(filepath, shift):
    if not os.path.exists(filepath):
        print("File does not exist:", filepath)
        return False
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        enc = f.read()
    dec = caesar_decrypt(enc, shift)
    outname = filepath + ".dec.txt"
    with open(outname, "w", encoding="utf-8") as f:
        f.write(dec)
    print("Decrypted (caesar) saved to:", outname)
    return True

def encrypt_file_xor(filepath, passphrase):
    if not os.path.exists(filepath):
        print("File does not exist:", filepath)
        return False
    key = make_key_from_pass(passphrase)
    with open(filepath, "rb") as f:
        data = f.read()
    enc = xor_bytes(data, key)
    outname = filepath + ".enc"
    with open(outname, "wb") as f:
        f.write(enc)
    print("Encrypted (xor) saved to:", outname)
    return True

def decrypt_file_xor(filepath, passphrase):
    if not os.path.exists(filepath):
        print("File does not exist:", filepath)
        return False
    key = make_key_from_pass(passphrase)
    with open(filepath, "rb") as f:
        data = f.read()
    dec = xor_bytes(data, key)
    
    outname = filepath + ".dec.txt"
    try:
        with open(outname, "wb") as f:
            f.write(dec)
        print("Decrypted (xor) saved to:", outname)
        return True
    except Exception as e:
        print("Could not save decrypted file as text:", e)
        return False

def show_menu():
    print("="*40)
    print("Text File Encryption & Decryption Tool")
    print("Methods available:")
    print("  1) caesar  - shift letters by N (text -> text)")
    print("  2) xor     - XOR with passphrase (works on bytes)")
    print()
    print("Examples:")
    print("  encrypt caesar myfile.txt 3")
    print("  decrypt caesar myfile.txt.enc 3")
    print("  encrypt xor myfile.txt mypassword")
    print("  decrypt xor myfile.txt.enc mypassword")
    print("="*40)

def main():
    
    if len(sys.argv) < 2:
        show_menu()
        print("No command-line args given. You can use interactive mode.")
        while True:
            cmd = input("Enter command (or 'quit'): ").strip()
            if cmd.lower() in ("quit", "exit"):
                break
            parts = cmd.split()
            if not parts:
                continue
            mode = parts[0].lower()
            if mode not in ("encrypt", "decrypt"):
                print("Use 'encrypt' or 'decrypt'.")
                continue
            if len(parts) < 3:
                print("Not enough arguments. See examples.")
                continue
            method = parts[1].lower()
            filepath = parts[2]
            if method == "caesar":
                if len(parts) < 4:
                    print("Provide shift number for caesar.")
                    continue
                try:
                    shift = int(parts[3]) % 26
                except:
                    print("Shift must be an integer.")
                    continue
                if mode == "encrypt":
                    encrypt_file_caesar(filepath, shift)
                else:
                    decrypt_file_caesar(filepath, shift)
            elif method == "xor":
                if len(parts) < 4:
                    print("Provide passphrase for xor.")
                    continue
                passphrase = parts[3]
                if mode == "encrypt":
                    encrypt_file_xor(filepath, passphrase)
                else:
                    decrypt_file_xor(filepath, passphrase)
            else:
                print("Unknown method:", method)
        print("Bye.")
        return

    # non-interactive mode (useful for scripts)
    # e.g. python encryption_tool.py encrypt caesar myfile.txt 3
    cmd = sys.argv[1].lower()
    if cmd not in ("encrypt", "decrypt"):
        print("First arg must be 'encrypt' or 'decrypt'")
        return
    if len(sys.argv) < 4:
        print("Not enough arguments. See help:")
        show_menu()
        return
    method = sys.argv[2].lower()
    filepath = sys.argv[3]

    if method == "caesar":
        if len(sys.argv) < 5:
            print("Provide shift number for caesar.")
            return
        try:
            shift = int(sys.argv[4]) % 26
        except:
            print("Shift must be an integer.")
            return
        if cmd == "encrypt":
            encrypt_file_caesar(filepath, shift)
        else:
            decrypt_file_caesar(filepath, shift)

    elif method == "xor":
        if len(sys.argv) < 5:
            print("Provide passphrase for xor.")
            return
        passphrase = sys.argv[4]
        if cmd == "encrypt":
            encrypt_file_xor(filepath, passphrase)
        else:
            decrypt_file_xor(filepath, passphrase)
    else:
        print("Unknown method:", method)

if __name__ == "__main__":
    main()
