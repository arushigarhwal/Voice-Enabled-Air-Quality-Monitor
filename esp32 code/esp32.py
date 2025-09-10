import urequests
import network
import time
from machine import Pin, ADC

ssid = 'Arushi'
password = 'arushiii'

sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.connect(ssid, password)

while not sta.isconnected():
    print("Connecting...")
    time.sleep(1)

print("Connected:", sta.ifconfig())

mq135 = ADC(Pin(34))
mq135.atten(ADC.ATTN_11DB)

while True:
    try:
        val = mq135.read()
        print("Sending:", val)
        r = urequests.post("http://192.168.234.103:5000/upload", json={"gas_value": val})
        r.close()
    except Exception as e:
        print("Error:", e)
    time.sleep(5)
