parsecs = pc = 3.086e+16
lightyears = ly = 9.461e+15
astronomical_units = au = 1.496e+11
nautical_miles = nmi = 1852.0
kilometers = km = 1000.0
meters = m = 1.0
centimeters = cm = 0.01
millimeters = mm = 0.001
miles = mi = 1609.34
yards = yd = 0.9144
feet = ft = 0.3048
inches = inch = 0.0254
nanometers = nm = 1e-9
micrometers = um = 1e-6
picometers = pm = 1e-12
femtometers = fm = 1e-15
angstroms = ang = 1e-10
plank_length = pl = 1.616255e-35

kilograms = kg = 1.0
grams = g = 0.001  
milligrams = mg = 1e-6
pounds = lb = 0.453592
ounces = oz = 0.0283495
tonnes = t = 1000.0
stones = st = 6.35029
earth_mass = me = 5.972e+24
jupiter_mass = mj = 1.898e+27
big_mac = bm = 0.225
kqac = kq = 100.0
mount_fiji = mf = 3.986e+19

celsius = c = (1.0, 273.15)  
fahrenheit = f = (5/9, 255.372)
kelvin = k = (1.0, 0.0)
heat_of_the_sun = hs = (1.0, 5778.0)
rankine = r = (5/9, 0.0)
temperature_that_would_kill_a_human = tthkah = (1.0, 42.0)
absolute_zero = az = (1.0, -273.15)
temperature_francium_melts = tfm = (1.0, 27.0)

units_to_meters = {
    "pc": parsecs,
    "ly": lightyears,
    "au": astronomical_units,
    "nmi": nautical_miles,
    "km": kilometers,
    "m": meters,
    "cm": centimeters,
    "mm": millimeters,
    "mi": miles,
    "yd": yards,
    "ft": feet,
    "inch": inches,
    "nm": nanometers,
    "um": micrometers,
    "pm": picometers,
    "fm": femtometers,
    "ang": angstroms,
    "pl": plank_length
}

units_to_kilograms = {
    "kg": kilograms,
    "g": grams,
    "mg": milligrams,
    "lb": pounds,
    "oz": ounces,
    "t": tonnes,
    "st": stones,
    "me": earth_mass,
    "mj": jupiter_mass,
    "bm": big_mac,
    "kq": kqac,
    "mf": mount_fiji
}

units_to_celsius = {
    "c": (1.0, 0.0),
    "f": (5/9, 32.0),
    "k": (1.0, 273.15),     
    "hs": (1.0, 5778.0),
    "r": (5/9, 491.67),
    "tthkah": (1.0, 42.0),
    "az": (1.0, -273.15),
    "tfm": (1.0, 27.0)
}



def to_celsius(value, unit):
    scale, offset = units_to_celsius[unit]
    return scale * (value - offset)

def from_celsius(value, unit):
    scale, offset = units_to_celsius[unit]
    return (value / scale) + offset




print("Units Converter")
converter = input("Weight, Temperature or Length? (w/t/l): ").lower()



if converter == 'w':
    print("Weight Converter")
    print("Supported units: kg, g, mg, lb, oz, t, st, me, mj, bm, kq, mf")
    from_unit = input("(Enter the unit to convert from): ").lower()
    to_unit = input("(Enter the unit to convert to): ").lower()
    amount = float(input("(Enter the amount to convert): "))

    amount_in_kilograms = amount * units_to_kilograms[from_unit]

    converted_amount = amount_in_kilograms / units_to_kilograms[to_unit]

    print(f"{amount} {from_unit} is equal to {converted_amount} {to_unit}")
elif converter == 't':
    print("Temperature Converter")
    print("Supported units: c, f, k, hs, r, tthkah, az, tfm")
    from_unit = input("(Enter the unit to convert from): ").lower()
    to_unit = input("(Enter the unit to convert to): ").lower()
    amount = float(input("(Enter the amount to convert): "))

    amount_in_celsius = to_celsius(amount, from_unit)
    converted_amount = from_celsius(amount_in_celsius, to_unit)

    print(f"{amount} {from_unit} is equal to {converted_amount} {to_unit}")

elif converter == 'l':
    print("Length Converter")
    print("Supported units: pc, ly, au, nmi, km, m, cm, mm, mi, yd, ft, inch, nm, um, pm, fm, ang, pl")
    from_unit = input("(Enter the unit to convert from): ").lower()
    to_unit = input("(Enter the unit to convert to): ").lower()
    amount = float(input("(Enter the amount to convert): "))

    amount_in_meters = amount * units_to_meters[from_unit]

    converted_amount = amount_in_meters / units_to_meters[to_unit]

    print(f"{amount} {from_unit} is equal to {converted_amount} {to_unit}")












# print("Supported units: pc, ly, au, nmi, km, m, cm, mm, mi, yd, ft, inch, nm, um, pm, fm, ang, pl")
# from_unit = input("(Enter the unit to convert from): ").lower()
# to_unit = input("(Enter the unit to convert to): ").lower()
# amount = float(input("(Enter the amount to convert): "))

# amount_in_meters = amount * units_to_meters[from_unit]

# converted_amount = amount_in_meters / units_to_meters[to_unit]

# print(f"{amount} {from_unit} is equal to {converted_amount} {to_unit}")



# print("What measurement do you want to convert from?")
# from_unit = input("Enter the unit (pc, ly, au, nmi, km, m, cm, mm, mi, yd, ft, inch, nm, um, pm, fm, ang, pl): ").lower()