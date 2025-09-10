from machine import I2S, Pin
import uarray as array
import time

# I2S configuration
sck_pin = Pin(26)   # SCK
ws_pin = Pin(25)    # WS
sd_pin = Pin(22)    # SD

audio_in = I2S(
    0,
    sck=sck_pin,
    ws=ws_pin,
    sd=sd_pin,
    mode=I2S.RX,
    bits=32,         # 16-bit samples
    format=I2S.MONO, # mono
    rate=8000,       # lower sample rate
    ibuf=1024
)


print("Listening to mic... Speak something!")

while True:
    buf = bytearray(1024)
    audio_in.readinto(buf)
    samples = array.array('h', buf)
    volume = sum(abs(s) for s in samples) // len(samples)
    print("Volume:", volume)
    max_val = max(samples)
    min_val = min(samples)
    print("Max:", max_val, "Min:", min_val)

    if volume > 1000:
        print("Sound Detected! Volume:", volume)
    else:
        print("Silence... Volume:", volume)

    time.sleep(0.2)
