# Carbon C7 RC2 • JLCPCB repeat assembly

[Physical orientation targets](orientation.csv) · [LCSC package photos](../Placement-reference.html)

For an identical repeat, first check the assembled prototype. Use the original PCBA order's repeat function and verify the original corrected production file is being reused. [JLCPCB's ordering instructions](https://jlcpcb.com/help/article/instructions-for-ordering) say repeat jobs usually reuse production files without a fresh engineering review. Confirm the order includes assembly and all 98 placements. If anything has changed, use a new reviewed job.

## Fresh uploads

The JLCPCB folder contains the original submission. The approved PNG records the physical result only. It does not specify JLCPCB's part-library zero angles, numerical edits or machine origins. A new upload needs placement confirmation. Ask JLCPCB for the corrected customer-format CPL or the rotation and offset changes for this order before relying on automatic placement. Do not import factory machine angles directly.

With USB at the top, compare all IC indices and connector openings with the private approved assembly image. Preserve U4's 6 mm antenna overhang and D1's left cathode. J3 and SW3 paired dots mark locating holes. Both dots near U9 are on the first pad. [JLCPCB marker convention](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2). Keep the order image private when sharing the design publicly.

## Local checks

Run `python3 reorder/check.py` from C7-RC2. The exporter and verification scripts also run this check. It compares all 98 submitted centers, angles, sides and stock codes against the archived input and checks physical pad directions separately. Any change needs review. The local check cannot certify the assembler's library mapping.

## First order review • 2026-12-30

Order history showed Economic PCBA, top side, five units, JLCPCB tooling holes and “Confirm Parts Placement” set to No. The separate email review used the corrected picture supplied privately. The original magenta and corrected red index marks showed no visible polarity reversal in the comparison. The order portal showed no corrected numerical CPL export. No numerical changes have been inferred from the two different rendering styles.

All 25 selected stock codes and their designator groups matched the local BOM. The supplier lists seven SW3 units for five placements. Each board has one SW3. The two extra units are a purchasing quantity difference. Every other listed quantity equals five times the board count for its designator group. The corrected view covers all 98 placement centers. These checks do not establish actual solder quality or operation in the AX-15.
