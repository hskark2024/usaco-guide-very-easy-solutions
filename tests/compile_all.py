from pathlib import Path
import os
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
build = root / "tests" / "build"
build.mkdir(exist_ok=True)
failed = []

# Some macOS installations retain several SDKs while the command-line compiler
# temporarily points at a newer SDK whose text stubs it cannot parse.  Selecting
# the oldest installed versioned SDK keeps the repository's C++17 verification
# usable; Linux and other platforms keep their normal environment unchanged.
compile_environment = os.environ.copy()
configured_sdk = Path(compile_environment.get("SDKROOT", ""))
if sys.platform == "darwin" and (
    not configured_sdk.name or configured_sdk.name == "MacOSX.sdk"
):
    sdk_parent = Path("/Library/Developer/CommandLineTools/SDKs")
    versioned_sdks = sorted(
        sdk_parent.glob("MacOSX[0-9]*.sdk"),
        key=lambda path: tuple(
            int(piece) for piece in path.stem.removeprefix("MacOSX").split(".")
        ),
    )
    if versioned_sdks:
        compile_environment["SDKROOT"] = str(versioned_sdks[0])

for src in sorted((root / "solutions").glob("*.cpp")):
    out = build / src.stem
    cmd = ["g++", "-std=c++17", "-O2", "-Wall", "-Wextra", str(src), "-o", str(out)]
    res = subprocess.run(
        cmd, capture_output=True, text=True, env=compile_environment
    )
    if res.returncode != 0:
        failed.append((src.name, res.stderr))
    else:
        print(f"compiled {src.name}")

if failed:
    for name, err in failed:
        print(f"\nFAILED {name}\n{err}", file=sys.stderr)
    sys.exit(1)
