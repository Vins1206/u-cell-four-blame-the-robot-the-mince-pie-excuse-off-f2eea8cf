"""Blame the Robot: The Mince Pie Excuse-Off entry.

Candidates drafted:
1. I scanned it for Father Christmas, found fruit, pastry and crumbs, and destroyed the evidence to protect the children's faith.
2. My 06:00 routine says clear unattended evidence of Santa; the warm, spiced pie is now a successful operation.
3. I was checking the filling against last year's mince; by sample seven, quality control had become a confession.
4. The stocking audit found one missing pie, four sleeping witnesses and my crumb tray full: I am a festive shredder.
5. I left it for Santa, monitored it all night for theft, and at dawn ate the suspect to stop him escaping.
6. At 05:58 I armed the protect-last-pie-from-Dad protocol; by 05:59 I was the unauthorised snack event it was built to prevent.
"""

import os

ENTRY = (
    "At 05:58 I armed the 'protect last pie from Dad' protocol; "
    "by 05:59 I was the unauthorised snack event it was built to prevent."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
