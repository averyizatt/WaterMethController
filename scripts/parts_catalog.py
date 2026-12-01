"""Orderable part numbers (rev D, November 2026 sourcing review).

Every line is a real manufacturer part number that distributor BOM tools (Mouser, Digi-Key) can match:
MPN fields hold only the part number, the maker is a separate column, and notes live in NOTES.
Picked for: active / recommended-for-new-designs status, many distributors, same footprint as before.
ALT lists drop-in alternates (same footprint and pinout) to use if the first choice is out of stock.
"""

# ref -> (manufacturer, MPN)
ORDER = {
    # --- semiconductors ------------------------------------------------------------------------
    "U1": ("Diodes Incorporated", "AP63205WU-7"),
    "U2": ("Texas Instruments", "TCAN1042VDRQ1"),  # automotive; MCP2562FD and TJA1057GT/3J backordered/obsolete at Mouser Nov 2026
    "U3": ("Texas Instruments", "UCC27517ADBVR"),
    "U6": ("Texas Instruments", "UCC27517ADBVR"),
    "U4": ("Seeed Studio", "113991114"),            # XIAO ESP32S3 (no pins needed)
    "U5": ("Texas Instruments", "INA240A1DR"),      # commercial grade of INA240A1QDRQ1 (long lead time)
    "Q1": ("Infineon", "IPD025N06NATMA1"),
    "Q2": ("Infineon", "IPD025N06NATMA1"),
    "Q3": ("Infineon", "IPD50P04P4L11ATMA2"),       # replaces IPD90P04P4L-04 (flagged not for new designs)
    "D1": ("Littelfuse", "SMBJ24A"),
    "D8": ("Littelfuse", "SMCJ24A"),
    "D2": ("Diodes Incorporated", "B340A-13-F"),    # replaces generic SS34
    "D10": ("Diodes Incorporated", "B360AM-13-F"),  # current Diodes 60 V 3 A SMA; Mouser 13k in stock Nov 2026
    "D3": ("onsemi", "MBR140SFT1G"),                # 40 V 1 A SOD-123FL, fits SOD-123 pads; 400k+ distributor stock
    "D9": ("onsemi", "MBR140SFT1G"),
    "D4": ("Lite-On", "LTST-C171KGKT"),
    "D5": ("onsemi", "NUP2105LT1G"),                # replaces PESD2CAN,215 (discontinued)
    "D6": ("Diodes Incorporated", "BZT52C15-7-F"),
    "D11": ("onsemi", "SZMMSZ5240BT1G"),            # 10 V 500 mW SOD-123, automotive; Mouser 43k in stock Nov 2026
    "D7": ("STMicroelectronics", "STPS1045B-TR"),
    # --- passives with a specific part ---------------------------------------------------------
    "L1": ("Wurth Elektronik", "74438357047"),      # WE-MAPI 4030 4.7 uH, replaces XAL4030-472ME (backordered)
    "C15": ("Panasonic", "EEH-ZA1H101P"),
    "C24": ("Panasonic", "EEH-ZA1H101P"),
    "R22": ("Vishay Dale", "WSLP25125L000FEA"),
    "F1": ("Littelfuse", "1812L050/60MR"),
    "F2": ("Bourns", "MF-NSMF020-2"),
    "F3": ("Keystone Electronics", "3568"),
    "J1": ("TE Connectivity", "1-776261-1"),
    "JP4": ("Wurth Elektronik", "61300211121"),
}

# generic chip resistors / capacitors: value + footprint -> (manufacturer, MPN)
YAGEO = {"1k": "1KL", "2.49k": "2K49L", "10k": "10KL", "18k": "18KL", "120R": "120RL", "680R": "680RL",
         "4.7k": "4K7L", "10R": "10RL", "100k": "100KL", "15k": "15KL"}
CAPS = {
    ("100nF", "0805"): ("Samsung Electro-Mechanics", "CL21B104KBCNNNC"),      # 50 V X7R
    ("100nF 50V", "0805"): ("Samsung Electro-Mechanics", "CL21B104KBCNNNC"),
    ("1uF 50V", "0805"): ("Yageo", "CC0805KKX7R9BB105"),                     # 50 V X7R, Mouser 467k Nov 2026
    ("10uF 25V", "0805"): ("Yageo", "CC0805KKX5R8BB106"),                    # 25 V X5R; TDK C2012X5R1C106K085AC is not for new designs
    ("22uF 16V", "1206"): ("Samsung Electro-Mechanics", "CL31A226MOHNNNE"),  # 16 V X5R 20 %, Mouser 58k Nov 2026
    ("10uF 50V", "1206"): ("Murata", "GRT31CR61H106KE01L"),                  # 50 V X5R automotive (AEC-Q200), Mouser 56k Nov 2026
    ("10uF 50V", "1210"): ("Samsung Electro-Mechanics", "CL32B106KBJNNNE"),  # 50 V X7R; TDK C3225X7R1H106K250AC out everywhere Dec 2026 (224-day lead)
}

# things that are not on the board but are needed to use it (for the ordering list only)
EXTRAS = [
    ("Littelfuse", "0297015.WXNV", 1, "F3", "15 A MINI blade fuse for the holder"),
    ("Wurth Elektronik", "60900213421", 1, "JP4", "2.54 mm jumper shunt for CAN termination (fits the Wurth 61300211121 header)"),
]
# The AMPSEAL harness side (plug 776273-1, CPA clip 2373965-1, gold sockets 770520-3) is not in the order BOM:
# Mouser has the plug backordered and sells the sockets only in reels of 5000.  See README "Harness".

# parts bought from DigiKey instead of Mouser (out of stock at Mouser)
SPARES = {"0297015.WXNV": 1}    # buy one spare blade fuse per order
DIGIKEY = {"UCC27517ADBVR"}
# parts neither Mouser nor DigiKey has (Dec 2026: AP63205WU-7 224-day lead, INA240A1DR 182-day lead at Mouser,
# 0 at DigiKey).  LCSC had 36k / 1k in stock.  Their LCSC numbers are in LCSC below.
LCSC_ORDER = {"AP63205WU-7", "INA240A1DR"}

# Mouser's own catalog numbers for the Mouser BOM, so their BOM tool matches exactly.  A bare manufacturer
# number can match the wrong maker: "3568" matched a Heyco vent plug, SMBJ24A is made by five companies.
MOUSER_PN = {
    "C3225X7R1H106K250AC": "810-C3225X7R1H106250", "CL21B104KBCNNNC": "187-CL21B104KBCNNNC",
    "CL32B106KBJNNNE": "187-CL32B106KBJNNNE",
    "CL31A226MOHNNNE": "187-CL31A226MOHNNNE", "CC0805KKX5R8BB106": "603-CC805KKX5R8BB106",
    "CC0805KKX7R9BB105": "603-CC805KKX7R9BB105", "EEH-ZA1H101P": "667-EEH-ZA1H101P",
    "GRT31CR61H106KE01L": "81-GRT31CR61H106KE1L", "SMBJ24A": "576-SMBJ24A", "B340A-13-F": "621-B340A-F",
    "MBR140SFT1G": "863-MBR140SFT1G", "LTST-C171KGKT": "859-LTST-C171KGKT", "NUP2105LT1G": "863-NUP2105LT1G",
    "BZT52C15-7-F": "621-BZT52C15-F", "STPS1045B-TR": "511-STPS1045B-TR", "SMCJ24A": "576-SMCJ24A",
    "B360AM-13-F": "621-B360AM-13-F", "SZMMSZ5240BT1G": "863-SZMMSZ5240BT1G", "1812L050/60MR": "576-1812L050/60MR",
    "MF-NSMF020-2": "652-MF-NSMF020-2", "3568": "534-3568", "1-776261-1": "571-1-776261-1",
    "61300211121": "710-61300211121", "74438357047": "710-74438357047", "IPD025N06NATMA1": "726-IPD025N06NATMA1",
    "IPD50P04P4L11ATMA2": "726-IPD50P04P4L11AT2", "WSLP25125L000FEA": "71-WSLP25125L000FEA",
    "TCAN1042VDRQ1": "595-TCAN1042VDRQ1", "113991114": "713-113991114", "INA240A1DR": "595-INA240A1DR",
    "0297015.WXNV": "576-0297015.WXNV", "60900213421": "710-60900213421",
}
for _v in ("1KL", "2K49L", "10KL", "18KL", "120RL", "680RL", "4K7L", "10RL", "100KL", "15KL"):
    MOUSER_PN["RC0805FR-07" + _v] = "603-RC0805FR-07" + _v
for _v in ("2K49L", "680RL"):
    MOUSER_PN["RC1206FR-07" + _v] = "603-RC1206FR-07" + _v

ALT = {
    "U2": "Microchip ATA6563-GAQW1 or MCP2562FD-E/SN, NXP TJA1051T/3/1J (all SOIC-8 with VIO on pin 5, same pinout)",
    "U1": "AP63205QWU-7 (automotive grade of the same chip)",
    "U5": "INA240A1D (same chip in tubes), INA240A1QDRQ1 (automotive grade); in stock at Mouser: ADI AD8418AWBRZ-RL "
          "(same SOIC-8 pinout and gain 20, but bend pin 4 up before soldering - ADI says NC must not be connected "
          "and this board grounds pin 4)",
    "Q3": "IPD85P04P4-07 (7.3 mohm, standard-level gate - fine with the 10 V gate clamp), SQD50P04-09L-GE3 (Vishay)",
    "L1": "Coilcraft XGL4030-472MEC or XAL4030-472MEC (same pads)",
    "D5": "SZNUP2105LT1G (automotive grade) or ST ESDCAN24-2BLY (same SOT-23 pinout)",
    "D3": "onsemi MBR0540T1G (40 V 0.5 A SOD-123)",
    "D2": "MCC SS34-LTP",
    "D10": "onsemi SSA36 (Mouser 16k in stock Nov 2026)",
    "D11": "onsemi MMSZ5240BT1G / MMSZ5240BT3G (commercial grade)",
    "C4": "Yageo CC1206MKX5R7BB226 (22 uF 16 V X5R 1206)",
    "C6": "Yageo CC0805KKX5R7BB106 (16 V version of the same part)",
    "C14": "Taiyo Yuden UMK212B7105KG-T (1 uF 50 V X7R 0805)",
    "C22": "TDK C3216X5R1H106K160AB (10 uF 50 V X5R 1206)",
    "C1": "TDK C3225X7R1H106K250AC (the original 10 uF 50 V X7R 1210)",
    "JP4": "Samtec TSW-102-07-G-S or Amphenol 77311-118-02LF (any 2-pin 2.54 mm vertical header)",
    "U3": "UCC27517ADBVT (250-piece reel) or UCC27517ADBVRG4 - same chip. NOT MCP1416 (different pinout) or FAN3111C (CMOS input, will not see 3.3 V logic)",
}


def lookup(p):
    """(manufacturer, MPN) for a design part, or ('', '') for parts that are not ordered (mounting holes)."""
    ref, val, fp = p["ref"], p["value"], p["fp"]
    if ref in ORDER:
        return ORDER[ref]
    if p["sym"] == "Device:R" and fp.endswith("R_1206_3216Metric"):
        return ("Yageo", "RC1206FR-07" + YAGEO[val])
    if p["sym"] == "Device:R" and fp.endswith("R_0805_2012Metric"):
        return ("Yageo", "RC0805FR-07" + YAGEO[val])
    if p["sym"] == "Device:C":
        size = fp.split("_")[2]  # C_0805_2012Metric -> 0805
        return CAPS[(val, size)]
    return ("", "")


# ---- JLCPCB assembly (JLCPCB parts library, looked up 2026-11-20; prices in outputs/jlcpcb/lcsc-prices.json)
# ASSEMBLY is NOT set, so the normal Mouser / DigiKey order stays as it is.  Make the files with
#     python scripts/jlc_assembly.py --estimate 5            the exact parts
#     python scripts/jlc_assembly.py --economy --estimate 5  plain passives swapped for JLCPCB "basic" parts
LCSC = {
    "C3225X7R1H106K250AC": "C138687",   # TDK out of stock at JLCPCB: Samsung CL32B106KBJNNNE (the listed alternate)
    "CL32B106KBJNNNE": "C138687",
    "CL21B104KBCNNNC": "C1711", "CL31A226MOHNNNE": "C1934",
    "CC0805KKX5R8BB106": ("C15850", "basic"),   # Yageo: 14 left, 161 minimum - Samsung CL21A106KAYNNNE, same 10 uF 25 V X5R
    "CC0805KKX7R9BB105": "C91185", "EEH-ZA1H101P": "C109086", "GRT31CR61H106KE01L": "C417124",
    "SMBJ24A": "C224017", "SMCJ24A": "C224045",            # Littelfuse, as designed
    "B340A-13-F": "C85098", "MBR140SFT1G": "C43381", "LTST-C171KGKT": "C98224", "NUP2105LT1G": "C14486",
    "BZT52C15-7-F": "C177014", "STPS1045B-TR": "C86596", "B360AM-13-F": "C95798", "SZMMSZ5240BT1G": "C604811",
    "1812L050/60MR": "C87383", "MF-NSMF020-2": "C185112", "74438357047": "C6707914", "IPD025N06NATMA1": "C3279005",
    "RC0805FR-071KL": "C95781", "RC1206FR-072K49L": "C137332", "RC0805FR-0710KL": "C84376",
    "RC0805FR-0718KL": "C114522", "RC0805FR-07120RL": "C114245", "RC1206FR-07680RL": "C137240",
    "RC0805FR-074K7L": "C60816", "RC0805FR-0710RL": "C96347", "RC0805FR-07100KL": "C96346",
    "RC0805FR-0715KL": "C114559",
    "TCAN1042VDRQ1": "C485806", "INA240A1DR": "C2060769", "AP63205WU-7": "C2071056", "UCC27517ADBVR": "C2653784",
    "113991114": "C20467913",            # Seeed XIAO ESP32S3, placed by JLCPCB as an SMD module
}
# same value, size and voltage as JLCPCB "basic" parts (no $3.07 loading fee each)
LCSC_ECONOMY = {
    "RC0805FR-071KL": ("C17513", "basic"), "RC0805FR-0710KL": ("C17414", "basic"), "RC0805FR-07120RL": ("C17437", "basic"),
    "RC0805FR-074K7L": ("C17673", "basic"), "RC0805FR-0710RL": ("C17415", "basic"), "RC0805FR-07100KL": ("C149504", "basic"),
    "RC0805FR-0715KL": ("C17475", "basic"),
    "CL21B104KBCNNNC": ("C49678", "basic"),      # Yageo 100 nF 50 V X7R 0805
    "CC0805KKX7R9BB105": ("C28323", "basic"),    # Samsung 1 uF 50 V X7R 0805
    "GRT31CR61H106KE01L": ("C13585", "basic"),   # Samsung 10 uF 50 V X5R 1206 (not AEC-Q200 like the Murata GRT)
}
# soldered by hand (bought on the Mouser order): through-hole parts, and parts JLCPCB has none of
JLC_HAND = {"J1", "F3", "JP4",      # AMPSEAL header, blade-fuse holder, jumper header (through-hole)
            "Q3", "R22"}            # IPD50P04 and the WSLP 5 mohm shunt: 0 in stock at JLCPCB
JLC_FEES = {"date": "2026-10-22", "eco_setup": 8.18, "eco_stencil": 1.53, "smt_joint": 0.0016, "eco_extended": 3.07,
            "std_setup": 25.56, "std_stencil": 8.21, "std_feeder": 1.53, "std_fixture": 16.42}
