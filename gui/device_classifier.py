
def classify_device(hostname, manufacturer):

    hostname = hostname.lower()
    manufacturer = manufacturer.lower()

    # ROUTERS / BOXES
    if any(word in hostname for word in [
        "bbox", "livebox", "freebox", "router",
        "gateway", "box"
    ]):
        return "Router"

    if any(word in manufacturer for word in [
        "cisco", "tp-link", "netgear", "ubiquiti",
        "mikrotik", "huawei"
    ]):
        return "Router"

    # SMARTPHONES
    if any(word in hostname for word in [
        "iphone", "android", "galaxy", "samsung",
        "pixel", "redmi", "xiaomi"
    ]):
        return "Smartphone"

    if any(word in manufacturer for word in [
        "apple", "samsung", "xiaomi", "oppo",
        "oneplus", "motorola", "google"
    ]):
        return "Smartphone / Mobile"

    # COMPUTERS
    if any(word in hostname for word in [
        "desktop", "laptop", "pc", "computer"
    ]):
        return "Computer"

    if any(word in manufacturer for word in [
        "dell", "lenovo", "hewlett", "intel",
        "acer", "microsoft", "gigabyte"
    ]):
        return "Computer"

    # PRINTERS
    if any(word in hostname for word in [
        "printer", "print"
    ]):
        return "Printer"

    if any(word in manufacturer for word in [
        "brother", "epson", "canon", "xerox",
        "ricoh", "kyocera"
    ]):
        return "Printer"

    # CONNECTED HOME APPLIANCES
    if any(word in hostname for word in [
        "fridge", "refrigerator", "freezer"
    ]):
        return "Smart Appliance"

    # SMART TV
    if any(word in hostname for word in [
        "smarttv", "smart-tv", "television"
    ]):
        return "Smart TV"

    if any(word in manufacturer for word in [
        "sony", "hisense", "tcl", "philips"
    ]):
        return "Smart TV"

    return "Unknown"
