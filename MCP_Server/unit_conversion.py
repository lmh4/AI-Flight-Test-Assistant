

def unit_conversion(data, units):
    new_data = data.copy()
    new_units = units.copy()
    for name, unit in units.items():
        if unit in ("m", "m/s", "m/s^2"):
            new_data[name] = new_data[name]*3.28084
            new_units[name] = unit.replace("m", "ft")
        elif unit == "hPa":
            new_data[name] = new_data[name]*2.08854
            new_units[name] = "lb/ft^2"
        elif unit == "K":
            new_data[name] = new_data[name]*1.8 - 459.67
            new_units[name] = "degF"



    return new_data, new_units

if __name__ == "__main__":
    import pandas as pd
    test_data = pd.DataFrame({"H": [1000.0], "TAS": [100.0], "MC": [0.5], "P": [1013.25], "T": [273.15]})
    test_units = {"H": "m", "TAS": "m/s", "MC": "Ma", "P": "hPa", "T": "K"}


    new_data, new_units = unit_conversion(test_data,test_units)

    print(test_data)
    print(new_data)
    print(new_units)
    