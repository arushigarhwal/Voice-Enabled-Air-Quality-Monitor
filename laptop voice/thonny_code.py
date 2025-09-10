## WORKS BEST


from machine import Pin, ADC, I2C
import time
import sh1106

# I2C OLED Setup (GPIO22=SCL, GPIO21=SDA)
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = sh1106.SH1106_I2C(128, 64, i2c)

# MQ135 on GPIO33
mq135 = ADC(Pin(33))
mq135.atten(ADC.ATTN_11DB)

# Main Loop
while True:
    val = mq135.read()
    voltage = round(val * (3.3 / 4095), 2)

    oled.fill(0)
    oled.text("Gas Monitor", 0, 0)
    oled.text("Value: {}".format(val), 0, 20)
    oled.text("Volt: {:.2f}V".format(voltage), 0, 35)

    # Alert level (optional)
    if val > 1000:
        oled.text("HIGH!", 0, 50)
    elif val > 600:
        oled.text("Moderate", 0, 50)
    else:
        oled.text("Good", 0, 50)

    oled.show()

    # Send value to laptop via serial
    print("GAS: {}".format(val))

    time.sleep(2)
