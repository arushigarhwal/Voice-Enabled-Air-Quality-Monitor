from machine import I2S, Pin
import math
import time
import struct

# === I2S Pin Definitions ===
SCK_PIN = 33     # Bit Clock (BCLK)
WS_PIN = 25      # Word Select (LRCLK)
SD_PIN = 32      # Data Out (DOUT from INMP441)

# === Initialize I2S Peripheral ===
audio_in = I2S(
    0,
    sck=Pin(SCK_PIN),
    ws=Pin(WS_PIN),
    sd=Pin(SD_PIN),
    mode=I2S.RX,
    bits=16,
    format=I2S.MONO,
    rate=16000,
    ibuf=1024
)

# === RMS Volume Calculation Function ===
def calculate_rms(buf):
    # Convert byte buffer to signed 16-bit samples
    samples = struct.unpack("<" + "h" * (len(buf) // 2), buf)
    sum_squares = sum(s * s for s in samples)
    rms = math.sqrt(sum_squares / len(samples))
    return rms

print("🎤 Speak, clap, or make a sound near the mic...")

# === Main Loop ===
try:
    while True:
        buf = bytearray(1024)
        audio_in.readinto(buf)
        volume = calculate_rms(buf) * 10  # Apply software gain here

        print("Volume:", round(volume, 2))

        time.sleep(1)

except KeyboardInterrupt:
    print("Stopping...")
finally:
    audio_in.deinit()
