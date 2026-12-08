"""مولّد تلقائياً — مكتبة adafruit_circuitpython_busdevice لـ APL.

مكتبة adafruit_bus_device للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adafruit_bus_device، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_FUNCS = {
    "ادافرويت_بوس_ديفيك_سبي_ديفيك_SPI_ديفيك": "adafruit_bus_device.spi_device.SPIDevice",
    "ادافرويت_بوس_ديفيك_ي_2_ك_ديفيك_I_2_C_ديفيك": "adafruit_bus_device.i2c_device.I2CDevice",
    "ادافرويت_بوس_ديفيك_ي_2_ك_ديفيك_I_2_C_ديفيك_اكتب": "adafruit_bus_device.i2c_device.I2CDevice.write",
    "ادافرويت_بوس_ديفيك_ي_2_ك_ديفيك_I_2_C_ديفيك_اكتب_ثين_ريدينتو": "adafruit_bus_device.i2c_device.I2CDevice.write_then_readinto",
    "ادافرويت_بوس_ديفيك_ي_2_ك_ديفيك_I_2_C_ديفيك_ريدينتو": "adafruit_bus_device.i2c_device.I2CDevice.readinto",
}

ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_CONSTS = {
}

IMPORT_MODULES = ['adafruit_bus_device', 'adafruit_bus_device.i2c_device', 'adafruit_bus_device.spi_device']
IMPORT_CHECK = r"(?<![\w.])(?:adafruit_bus_device)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_HELP = [
    "# adafruit_circuitpython_busdevice - مكتبة adafruit_bus_device للغة APL",
]

_ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_circuitpython_busdevice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_CONSTS:
        return ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_CONSTS[word]
    if word in ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_FUNCS:
        return ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_CIRCUITPYTHON_BUSDEVICE_TOKEN.sub(_adafruit_circuitpython_busdevice_replace, text)
