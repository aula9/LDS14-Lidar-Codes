import serial
import time

def simple_lidar_test(port='COM3', baudrate=115200):
    """Simple test for the LIDAR sensor"""
    try:
        # Connect to the serial port
        ser = serial.Serial(port, baudrate, timeout=1)
        print(f"✅ Connected to {port}")
        
        # Send start scan command
        start_cmd = bytes([0xA5, 0x60])
        ser.write(start_cmd)
        ser.flush()
        print("🔄 Started scanning...")
        
        # Read and display raw data
        print("📊 Reading data... (Press Ctrl+C to stop)")
        
        while True:
            if ser.in_waiting > 0:
                data = ser.read(ser.in_waiting)
                print(f"📥 Received {len(data)} bytes:")
                print(f"   Raw data: {data[:20].hex()}...")  # First 20 bytes only
                print(f"   ASCII values: {data[:20]}")  # As ASCII values
                
                # Display as bytes
                print("   As bytes:")
                for i, byte in enumerate(data[:20]):
                    print(f"     [{i}]: 0x{byte:02X} ({byte})")
                
                print("-" * 40)
                
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n⏹️ Stopped reading")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'ser' in locals():
            # Send stop command
            stop_cmd = bytes([0xA5, 0x65])
            ser.write(stop_cmd)
            ser.flush()
            ser.close()
            print("🔌 Connection closed")

# Run the test
if __name__ == "__main__":
    print("Simple LDS14 Lidar Test")
    port = input("Enter COM port (default COM3): ").strip() or 'COM3'
    simple_lidar_test(port)
