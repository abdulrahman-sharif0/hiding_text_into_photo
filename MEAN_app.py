import argparse
import importlib
import io
import os
import shutil
import sys
from contextlib import redirect_stdout
from pathlib import Path
from PIL import Image


def _load_crypto_module():
    return importlib.import_module("ASE_abdulrahman (1)")


def _load_extract_module():
    return importlib.import_module("LSP_Hide")


def run_hide_via_teammate_script(input_image: str, message_or_hex: str, output_image: str) -> None:
    """
    يشغّل lsb_hide_function.py كما هو دون تعديله، ويمرر له المدخلات عبر stdin،
    ثم ينقل stego_image.png الناتج إلى مسار الإخراج المطلوب إن لزم الأمر.
    """
    simulated_inputs = f"{input_image}\n{message_or_hex}\n"
    old_stdin = sys.stdin
    sys.stdin = io.StringIO(simulated_inputs)
    try:
        buf = io.StringIO()
        with redirect_stdout(buf):
            if "lsb_hide_function" in sys.modules:
                importlib.reload(sys.modules["lsb_hide_function"])
            else:
                importlib.import_module("lsb_hide_function")
        out_text = buf.getvalue()
        if "Error:" in out_text:
            raise ValueError(out_text.strip())
    finally:
        sys.stdin = old_stdin

    generated_default = Path("stego_image.png")
    target_path = Path(output_image)
    if generated_default.exists():
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(generated_default), str(target_path))


def encode_workflow(text: str, password: str, input_image: str, output_image: str) -> int:
    try:
        if not output_image.lower().endswith(".png"):
            raise ValueError("Output image must be .png to preserve LSB bits.")

        crypto_mod = _load_crypto_module()
        encrypted_bytes = crypto_mod.encrypt_text(text, password)

        # تمرير البيانات المشفرة كنص hex عبر لسان حال lsb_hide_function.py دون تعديله
        encrypted_hex = encrypted_bytes.hex()
        run_hide_via_teammate_script(input_image, encrypted_hex, output_image)

        print(f"[OK] Encrypted with AES and hidden via lsb_hide_function.py -> {output_image}")
        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


def decode_workflow(stego_image: str, password: str) -> int:
    try:
        extract_mod = _load_extract_module()
        crypto_mod = _load_crypto_module()

        extracted_raw = extract_mod.extract_message(stego_image)
        encrypted_bytes = bytes.fromhex(extracted_raw.decode("utf-8"))
        plain_text = crypto_mod.decrypt_text(encrypted_bytes, password)

        print("[OK] Extracted and decrypted message:")
        print("-" * 40)
        print(plain_text)
        print("-" * 40)
        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


def interactive_cli() -> None:
    while True:
        print("\n=== Person 4 CLI (Using Teammates' Files As-Is) ===")
        print("1) Encrypt & Hide")
        print("2) Extract & Decrypt")
        print("3) Exit")
        choice = input("Choose (1-3): ").strip()

        if choice == "1":
            text = input("Secret text: ")
            password = input("Password: ")
            in_img = input("Input PNG path: ").strip()
            out_img = input("Output PNG path: ").strip()
            encode_workflow(text, password, in_img, out_img)
        elif choice == "2":
            stego_img = input("Stego image path: ").strip()
            password = input("Password: ")
            decode_workflow(stego_img, password)
        elif choice == "3":
            break
        else:
            print("[!] Invalid choice.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Person 4 CLI for AES + LSB Project")
    sub = parser.add_subparsers(dest="command")

    p_enc = sub.add_parser("encode", help="Encrypt text and hide inside PNG")
    p_enc.add_argument("-t", "--text", required=True)
    p_enc.add_argument("-p", "--password", required=True)
    p_enc.add_argument("-i", "--input", required=True)
    p_enc.add_argument("-o", "--output", required=True)

    p_dec = sub.add_parser("decode", help="Extract from image and decrypt")
    p_dec.add_argument("-i", "--input", required=True)
    p_dec.add_argument("-p", "--password", required=True)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "encode":
        return encode_workflow(args.text, args.password, args.input, args.output)
    if args.command == "decode":
        return decode_workflow(args.input, args.password)

    interactive_cli()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())