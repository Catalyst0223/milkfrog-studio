"""Read-only check of edit-relative timing, two production CSV schemas and PCM WAV."""
import argparse
import csv
from decimal import Decimal
from fractions import Fraction
import wave


def parse_tc(tc, fps):
    parts = tc.strip().split(":")
    if len(parts) not in (2, 4) or not all(p.isdigit() for p in parts):
        raise ValueError(f"Invalid timecode {tc!r}")
    h, m, s, f = ([0, 0] if len(parts) == 2 else []) + list(map(int, parts))
    if m >= 60 or (len(parts) == 4 and s >= 60) or f >= fps:
        raise ValueError(f"Timecode out of range {tc!r}")
    return ((h * 60 + m) * 60 + s) * fps + f


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, required=True)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--at", nargs="+", default=[])
    parser.add_argument("--wav")
    parser.add_argument("--cues")
    args = parser.parse_args()
    fps, rate = args.fps, args.rate
    count = args.last - args.first + 1
    if min(count, fps, rate) < 1 or rate % fps:
        parser.error("Check inclusive range. Require positive fps and integral samples per frame.")
    step = rate // fps
    print(f"{count} frames / {float(Fraction(count, fps)):.6f} s / {count * step} samples per channel")
    errors = []

    def expect(label, value, expected):
        if value != expected:
            errors.append(f"{label} got {value!r}, expected {expected!r}")

    try:
        for tc in args.at:
            n = parse_tc(tc, fps)
            if n >= count:
                raise ValueError(f"{tc} is outside visible frames")
            print(f"{tc} -> F{n + args.first}   local {n + 1}   sample {n * step}")
        if args.wav:
            with wave.open(args.wav, "rb") as w:
                print(f"WAV {w.getnchannels()}ch {w.getsampwidth()*8}bit {w.getframerate()}Hz")
                expect("WAV rate", w.getframerate(), rate)
                expect("WAV samples", w.getnframes(), count * step)
                actual = 0
                while True:
                    data = w.readframes(65536)
                    if not data:
                        break
                    actual += len(data)
                expect("PCM bytes", actual, w.getnframes()*w.getnchannels()*w.getsampwidth())
        if args.cues:
            if (fps, rate) != (24, 48000):
                raise ValueError("Both production CSV schemas use 24 fps / 48 kHz")
            with open(args.cues, encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                columns = set(reader.fieldnames or [])
                events = {"事件","剪辑时间码 24fps","起点（秒）","Blender 起始帧","48kHz 起始采样"}
                spans = {"工程首帧","工程末帧含","预览首帧从1起","预览末帧含","预览入点24fps","预览出点不含","起采样48kHz","止采样不含"}
                if not (events <= columns or spans <= columns):
                    raise ValueError("Unrecognized CSV header")
                rows = 0
                for row in reader:
                    rows += 1
                    line = f"CSV line {reader.line_num}"
                    try:
                        if events <= columns:
                            n = int(row["Blender 起始帧"]) - args.first
                            if not (0 <= n < count or (n == count and row["事件"].strip() == "出点")):
                                raise ValueError("Outside event range")
                            expect(line+" TC", parse_tc(row["剪辑时间码 24fps"], fps), n)
                            expect(line+" sample", int(row["48kHz 起始采样"]), n * step)
                            if abs(Decimal(row["起点（秒）"]) - Decimal(n)/fps) > Decimal("0.00001"):
                                errors.append(line+" seconds mismatch")
                        else:
                            a = int(row["工程首帧"]) - args.first
                            b = int(row["工程末帧含"]) - args.first + 1
                            if not 0 <= a < b <= count:
                                raise ValueError("Outside span range")
                            for col, target in [("预览首帧从1起",a+1),("预览末帧含",b),
                                                ("起采样48kHz",a*step),("止采样不含",b*step)]:
                                expect(line+" "+col, int(row[col]), target)
                            expect(line+" in", parse_tc(row["预览入点24fps"], fps), a)
                            expect(line+" out", parse_tc(row["预览出点不含"], fps), b)
                    except (TypeError, ArithmeticError, ValueError) as exc:
                        errors.append(f"{line} {exc}")
                if not rows:
                    raise ValueError("Empty CSV")
                print(f"CSV {rows} rows")
    except (OSError, EOFError, wave.Error, csv.Error, ValueError) as exc:
        errors.append(str(exc) or "Unexpected EOF")
    if errors:
        parser.error("\n".join(errors))
    print("OK")

if __name__ == "__main__":
    main()
