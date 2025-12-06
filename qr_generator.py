# qr_generator.py
import qrcode
from pathlib import Path
from datetime import datetime

QR_FOLDER = Path("qr_codes")
QR_FOLDER.mkdir(exist_ok=True)

def generate_sticker_code(user_id: int) -> str:
    year = datetime.now().year % 100
    return f"{year:02d}-{int(user_id):05d}"

def generate_user_qr(user_id, name=None, age=None, address=None, contact=None,
                     department=None, sr_code=None, work_type=None, vehicle_plate=None):
    """
    Generate a QR that contains ONLY the sticker_code string (plain text).
    Returns (sticker_code, qr_file_path)
    """
    sticker_code = generate_sticker_code(user_id)
    # For maximum reliability we encode the sticker code *as plain text only*:
    qr_data = sticker_code

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    qr_file = QR_FOLDER / f"{sticker_code}.png"
    img.save(qr_file)

    return sticker_code, str(qr_file)
