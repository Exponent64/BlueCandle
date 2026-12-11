#!/usr/bin/python3 -I

# SPDX-FileCopyrightText: Copyright 2026 Exponent64
#
# SPDX-License-Identifier: Apache-2.0

import sys
from os import environ
from pathlib import Path
from re import MULTILINE, PatternError, sub
from typing import Final

OS_INFO_FILE: Final[Path] = Path("/usr/lib/os-release")

IMAGE_NAME: Final[str] = environ["IMAGE_NAME"]
IMAGE_PRETTY_NAME: Final[str] = "bluecandle"
IMAGE_REAL_NAME: Final[str] = "BlueCandle"
HOME_URL: Final[str] = "https://github.com/Exponent64/BlueCandle"
DOCUMENTATION_URL: Final[str] = "https://github.com/Exponent64/BlueCandle/tree/main/docs"
SUPPORT_URL: Final[str] = "https://github.com/Exponent64/BlueCandle/issues"
BUG_SUPPORT_URL: Final[str] = "https://github.com/Exponent64/BlueCandle/issues"

SUBSTITUTIONS: Final[list[tuple[str, str]]] = [
    (r"^VARIANT_ID=.*", f"VARIANT_ID={IMAGE_NAME}"),
    (r"^PRETTY_NAME=.*", f'PRETTY_NAME="{IMAGE_REAL_NAME} (powered by secureblue)"'),
    (r"^NAME=.*", f'NAME="{IMAGE_REAL_NAME}"'),
    (r"^HOME_URL=.*", f'HOME_URL="{HOME_URL}"'),
    (r"^DOCUMENTATION_URL=.*", f'DOCUMENTATION_URL="{DOCUMENTATION_URL}"'),
    (r"^SUPPORT_URL=.*", f'SUPPORT_URL="{SUPPORT_URL}"'),
    (r"^BUG_REPORT_URL=.*", f'BUG_REPORT_URL="{BUG_SUPPORT_URL}"'),
    (r'^CPE_NAME="cpe:/o:secureblue:secureblue', f'CPE_NAME="cpe:/o:Exponent64:{IMAGE_REAL_NAME}'),
    (r"^DEFAULT_HOSTNAME=.*", f"DEFAULT_HOSTNAME={IMAGE_PRETTY_NAME}"),
    (r"^ID=secureblue", f"ID={IMAGE_PRETTY_NAME}"),
    (r'^IMAGE_ID="sericea', f'IMAGE_ID="{IMAGE_PRETTY_NAME}'),
    (r'-hardened"$', '"'),
]


def main() -> int:
    try:
        os_info_contents: str = OS_INFO_FILE.read_text()
        for pattern, replacement in SUBSTITUTIONS:
            os_info_contents = sub(pattern, replacement, os_info_contents, flags=MULTILINE)
        OS_INFO_FILE.write_text(os_info_contents)

    except (OSError, PatternError) as error:
        print(error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
