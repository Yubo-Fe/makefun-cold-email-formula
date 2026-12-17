"""Write one reusable cold email formula to /output/entry.txt.

Built for make.fun's "Cold Email Formula Any Sales Team Can Send" bounty:
at most 1000 characters, with subject line variants, a personalized opener
template, one clear call to action and a follow-up message, copy-paste
ready for any product.
"""

import os

FORMULA = """Subject lines (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain_point}}
2. How {{similar_company}} cut {{metric}} by {{result}}
3. {{pain_point}} at {{company}}?
4. {{first_name}}, 15 minutes on {{metric}}?

Hi {{first_name}},

Saw {{company}} is {{trigger: hiring, expanding, launching X}} — teams at that stage usually tell us {{pain_point}} starts eating {{cost: hours, budget, deals}}. We help {{team}} {{outcome}} without {{objection: extra headcount, switching tools}}; {{similar_company}} saw {{result}} within {{timeframe}}.

Open to a 15-minute look at how it would work for {{company}}? No pitch deck, just the numbers. If it is not a fit, say the word and I will close the loop.

— {{your_name}}, {{title}} at {{product}}

Follow-up (send on day 3):
Hi {{first_name}}, floating this back up. Should I send the 2-minute breakdown of how {{similar_company}} got {{result}}, or is {{pain_point}} not a priority this quarter? Either answer helps. — {{your_name}}"""


def main():
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(FORMULA)
    print(f"\n[{len(FORMULA)} characters]")


if __name__ == "__main__":
    main()
