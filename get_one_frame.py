import serial
import time

def get_one_frame(port="COM3", baud=115200):
    try:
        ser = serial.Serial(port, baud, timeout=1)
        time.sleep(0.5)

        # Start scan command
        ser.write(bytes([0xA5, 0x60]))
        time.sleep(0.3)

        print("🔄 Waiting for first frame...")

        data_buffer = b""

        while True:
            if ser.in_waiting > 0:
                data_buffer += ser.read(ser.in_waiting)

                # Find frame start
                start_index = data_buffer.find(b'\x54\x2C')

                if start_index != -1:
                    # Need at least 47 bytes — according to LDS14 DataSheet
                    FRAME_LENGTH = 47  

                    if len(data_buffer) >= start_index + FRAME_LENGTH:
                        frame = data_buffer[start_index:start_index+FRAME_LENGTH]

                        print("\n✅ Full frame captured:")
                        print(frame.hex())

                        print("\n📦 Bytes:")
                        for i, b in enumerate(frame):
                            print(f"[{i:02d}] 0x{b:02X} ({b})")

                        # Send frame even if longer — don't cut
                        return frame

            time.sleep(0.01)

    except Exception as e:
        print("❌ Error:", e)

    finally:
        try:
            ser.write(bytes([0xA5, 0x65]))  # Stop scanning
            ser.close()
        except:
            pass


if __name__ == "__main__":
    frame = get_one_frame()
