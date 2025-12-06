# scanner.py
import time
import re

try:
    import cv2
except Exception as e:
    raise ImportError("OpenCV (cv2) is required for scanner.py: " + str(e))

# prefer pyzbar for broader barcode support; fall back to cv2.QRCodeDetector for QR only
try:
    from pyzbar import pyzbar
    _HAS_PYZBAR = True
except Exception:
    _HAS_PYZBAR = False

def start_camera_scanner(callback, camera_index=0, window_title="Scanner - press 'q' to stop", quit_key='q'):
    """
    Non-blocking to caller in a thread: opens camera and calls callback(raw_text) whenever something is decoded.
    Debounce ensures callback isn't spammed by multiple frames of same code.
    This function blocks until user presses 'q' in the window or camera fails.
    """
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open camera index {camera_index}")

    debounce_time = 1.0
    last_text = None
    last_time = 0.0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                # brief sleep to avoid tight loop on failure
                time.sleep(0.1)
                continue

            found_text = None
            if _HAS_PYZBAR:
                decoded = pyzbar.decode(frame)
                for obj in decoded:
                    try:
                        raw = obj.data.decode('utf-8', errors='ignore').strip()
                    except Exception:
                        raw = None
                    if raw:
                        found_text = raw
                    pts = obj.polygon
                    if pts:
                        # draw polygon
                        pts_t = [(p.x, p.y) for p in pts]
                        for i in range(len(pts_t)):
                            cv2.line(frame, pts_t[i], pts_t[(i+1) % len(pts_t)], (0,255,0), 2)
                        try:
                            cv2.putText(frame, raw, (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                        except Exception:
                            pass
                    # only draw first detected for this frame
                    if found_text:
                        break
            else:
                # fallback: OpenCV QRCode detector (QR only)
                detector = cv2.QRCodeDetector()
                raw, bbox, _ = detector.detectAndDecode(frame)
                if raw:
                    found_text = raw.strip()
                if bbox is not None and len(bbox) > 0:
                    pts = bbox.astype(int).reshape(-1, 2)
                    for i in range(len(pts)):
                        cv2.line(frame, tuple(pts[i]), tuple(pts[(i+1) % len(pts)]), (0,255,0), 2)
                    try:
                        cv2.putText(frame, found_text or "", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                    except Exception:
                        pass

            # debounce & call callback
            now = time.time()
            if found_text:
                if found_text != last_text or (now - last_time) > debounce_time:
                    last_text = found_text
                    last_time = now
                    try:
                        callback(found_text)
                    except Exception:
                        # swallow exceptions from callback so scanner keeps running
                        pass

            cv2.imshow(window_title, frame)
            if cv2.waitKey(1) & 0xFF == ord(quit_key):
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()
