from PIL import Image


def bits_to_bytes(bits: str) -> bytes:
    """يحول سلسلة نصية من البتات (0 و 1) إلى كائن bytes."""
    if len(bits) % 8 != 0:
        raise ValueError("عدد البتات يجب أن يكون من مضاعفات 8 لتحويله إلى بايتات.")

    byte_array = bytearray()
    for i in range(0, len(bits), 8):
        chunk = bits[i : i + 8]
        byte_array.append(int(chunk, 2))
    return bytes(byte_array)


def extract_message(image_path: str, length_in_bits: bool = False) -> bytes:
    """
    يستخرج البيانات المشفرة من صورة بصيغة PNG تم إخفاء البيانات فيها بطريقة LSB.
    يفترض أن أول 32 بت تمثل طول البيانات:
    - إذا length_in_bits=False: الطول يمثل عدد البايتات (الأكثر شيوعاً).
    - إذا length_in_bits=True: الطول يمثل عدد البتات مباشرة.
    """
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    # جمع كل أضعف بت (LSB) من قنوات R, G, B لكل بكسل
    lsb_stream = []
    for r, g, b in pixels:
        lsb_stream.append(str(r & 1))
        lsb_stream.append(str(g & 1))
        lsb_stream.append(str(b & 1))

    all_bits = "".join(lsb_stream)

    if len(all_bits) < 32:
        raise ValueError("الصورة صغيرة جداً ولا تحتوي على ترويسة الطول (32 بت).")

    # 1) قراءة أول 32 بت لمعرفة الطول
    length_bits = all_bits[:32]
    payload_length = int(length_bits, 2)

    # تحديد عدد البتات المطلوب قراءتها بعد أول 32 بت
    total_payload_bits = payload_length * 8 if not length_in_bits else payload_length
    start_idx = 32
    end_idx = start_idx + total_payload_bits

    if end_idx > len(all_bits):
        raise ValueError("طول البيانات المسجل أكبر من سعة الصورة المتاحة.")

    # 2) استخراج بتات الرسالة المشفرة
    message_bits = all_bits[start_idx:end_idx]

    # 3) تحويل البتات إلى bytes لتسليمها لمرحلة فك التشفير
    return bits_to_bytes(message_bits)