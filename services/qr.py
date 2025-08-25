import qrcode
import io
import base64

def to_b64_png(data: str) -> str:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create image without PIL dependency
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save to bytes buffer
    buf = io.BytesIO()
    img.save(buf)
    buf.seek(0)
    
    # Convert to base64
    return base64.b64encode(buf.getvalue()).decode("utf-8")
