# Assembly check · top view

[Order files](../order/) · [Full placement table](orientation.csv) · [Parts and ordering](../../docs/01-parts.md)

![Top assembly with pin 1 markers](../Assembly.svg)

Compare the assembler’s preview with the board **USB up**. Gold dots identify pad 1. Check pin numbers and openings before approving. [JLCPCB red markers](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2) can also indicate locating holes. Catalog photos show package features in arbitrary orientations.

| Reference | Part | Check |
|---|---|---|
| [J8,J9](https://assets.lcsc.com/images/lcsc/900x900/20220722_JST-S12B-PH-SM4-TB-LF-SN_C378994_front.jpg) | [S12B-PH-SM4-TB(LF)(SN)](https://www.lcsc.com/product-detail/C378994.html) | Open left, first contact at top. |
| [U7,U8](https://assets.lcsc.com/images/lcsc/900x900/20221231_Nexperia-74HCT4051D-118_C87239_front.jpg) | [74HCT4051D,118](https://www.lcsc.com/product-detail/C87239.html) | Pin 1 upper left. Pin 8 lower left, pin 16 upper right. |
| [U9](https://assets.lcsc.com/images/lcsc/900x900/20221228_Nexperia-74HCT4066D-118_C5998_front.jpg) | [74HCT4066D,118](https://www.lcsc.com/product-detail/C5998.html) | Pin 1 upper left, pin 7 GND lower left, pin 14 M5 upper right. Both red dots lie on the same first pad. |
| [U1,U2](https://assets.lcsc.com/images/lcsc/900x900/20261229_Nexperia-74HC595D-118_C5947_front.jpg) | [74HC595D,118](https://www.lcsc.com/product-detail/C5947.html) | Pin 1 upper left. Pin 8 lower left, pin 16 upper right. |
| [Q1,Q2,Q3,Q4](https://assets.lcsc.com/images/lcsc/900x900/20221229_Alpha---Omega-Semicon-AO3400A_C20917_front.jpg) | [AO3400A](https://www.lcsc.com/product-detail/C20917.html) | Single drain lead up. Gate lower left, source lower right. |
| [J7](https://assets.lcsc.com/images/lcsc/900x900/20230110_JST-S3B-PH-SM4-TB-LF-SN_C265101_front.jpg) | [S3B-PH-SM4-TB(LF)(SN)](https://www.lcsc.com/product-detail/C265101.html) | Open down. Left to right, RAW, GND, M5. |
| [D1](https://assets.lcsc.com/images/lcsc/900x900/20251214_MDD-Microdiode-Semiconductor-SS34_C8678_front.jpg) | [SS34](https://www.lcsc.com/product-detail/C8678.html) | Cathode band left, toward VIN. Anode right, toward J7.1 RAW. |
| [U3](https://assets.lcsc.com/images/lcsc/900x900/20230130_Diodes-Incorporated-AP63205WU-7_C2071056_front.jpg) | [AP63205WU-7](https://www.lcsc.com/product-detail/C2071056.html) | Pin 1 upper left, feedback. Pin 6 upper right, bootstrap. |
| [U4](https://assets.lcsc.com/images/lcsc/900x900/20230121_Espressif-Systems-ESP32-C3-WROOM-02-N4_C2934560_front.jpg) | [ESP32-C3-WROOM-02-N4](https://www.lcsc.com/product-detail/C2934560.html) | Antenna beyond top edge by 6 mm. First left pad 3V3, second EN. |
| [SW1,SW2](https://assets.lcsc.com/images/lcsc/900x900/20181028_XKB-Connection-TS-1187A-B-A-B_C318884_front.jpg) | [TS-1187A-B-A-B](https://www.lcsc.com/product-detail/C318884.html) | Nonpolar. Leads left and right. Confirm buttons open when released. |
| [SW3](https://assets.lcsc.com/images/lcsc/900x900/20260526_G-Switch-MS-22C01-G010_C2837066_front.jpg) | [MS-22C01-G010](https://www.lcsc.com/product-detail/C2837066.html) | Actuator slides left and right. Two red dots coincide with locating holes. Verify SAFE left before use. |
| [J3](https://assets.lcsc.com/images/lcsc/900x900/20260525_Korean-Hroparts-Elec-TYPE-C-31-M-12_C165948_front.jpg) | [TYPE-C-31-M-12](https://www.lcsc.com/product-detail/C165948.html) | Open up. Two red dots coincide with locating holes. |
| [U6](https://assets.lcsc.com/images/lcsc/900x900/20231214_Texas-Instruments-TPS2116DRLR_C3235557_front.jpg) | [TPS2116DRLR](https://www.lcsc.com/product-detail/C3235557.html) | Pin 1 upper left. Verify against package index, too small to read reliably in the photo. |
| [U5](https://assets.lcsc.com/images/lcsc/900x900/20190715_Texas-Instruments-TLV1117LV33DCYR_C15578_front.jpg) | [TLV1117LV33DCYR](https://www.lcsc.com/product-detail/C15578.html) | Wide tab left. On right from top to bottom, input, output, ground (pin 1). |
| [U10,U11,U12](https://assets.lcsc.com/images/lcsc/900x900/20230221_Texas-Instruments-SN74LV165ADR_C273656_front.jpg) | [SN74LV165ADR](https://www.lcsc.com/product-detail/C273656.html) | Pin 1 upper left. Pin 8 lower left, pin 16 upper right. |

The order folder preserves the submitted placement file. JLCPCB supplied a corrected preview without a corrected numerical CPL. Require a fresh placement review on each upload. Run `python3 reorder/check.py` inside hardware to check all 98 submitted positions and pad directions. This cannot verify a supplier’s machine rotation settings.
