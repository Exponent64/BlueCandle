#!/usr/bin/python3 -I

# SPDX-FileCopyrightText: Copyright 2026 Exponent64
#
# SPDX-License-Identifier: Apache-2.0

import sys
from pathlib import Path
from shutil import rmtree
from subprocess import CalledProcessError, run
from typing import Final

PATCHES_DIR: Final[Path] = Path("/root/patches")
PATCH_ARGS: Final[list[str]] = [
    "--directory=/",
    "--forward",
    "--strip=1",
    "--no-backup-if-mismatch",
    "--verbose",
]


def main() -> int:
    try:
        for patch in sorted(PATCHES_DIR.glob("*.patch")):
            run(["/usr/bin/patch", *PATCH_ARGS, f"--input={patch}"], check=True)
        rmtree(PATCHES_DIR)

    except (CalledProcessError, OSError) as error:
        print(error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
