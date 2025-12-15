# Helper for barcode scanning
# Currently mostly handled in UI via event binding (Enter key)
# This file serves as a placeholder for advanced logic (USB HID RAW reading usually not needed for basic scanners)

def parse_barcode_input(input_str):
    """
    Cleans scanner input (removes newlines, control chars)
    """
    return input_str.strip()
