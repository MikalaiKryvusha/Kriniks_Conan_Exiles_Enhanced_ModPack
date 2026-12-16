"""Ironlight 1.4.1 daily state selection. See KUMM bugs/194 and Workshop 3741725671."""
import csv
import hashlib
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kismet
import locres

ROOT = Path(__file__).resolve().parents[1] / "localization"


# The widget fills each menu using the enum display name, but its original
# mapStringToEnum expects English tokens. Only adapt the three input events.
STATES = "sleeping idle duty training work logistics nothing home living-settlements direct-target".split()
WIDGET_SHA = "73fc9a5e9868a46867dd62dfbe0a47de41d4c534d0c9d1c0ccaf7366dc803b5b"


def event(script, friendly, different):
    # Reuse the cooked widget's own imports and parameter access. A matching
    # option forwards the canonical token to its original event entry exactly
    # once. An empty/stale selection returns without sending anything.
    cases = []
    for value, token in enumerate(STATES):
        label = friendly + b"\x24" + bytes([value]) + b"\x16"
        condition = different + script[17:34] + label + b"\x16"
        forward = script[:17] + b"\x1f" + token.encode("ascii") + b"\0" + script[34:-1]
        cases.append((condition, forward))
    # EX_JumpIfNot(NotEqual(...)) targets the matching arm. Offsets in VM
    # memory differ from disk offsets. Let the existing reader measure them.
    # The widget repopulates its three selectors with ESelectInfo::Direct
    # (3). Do not send three writes just for opening or refreshing the row.
    # -60 = NotEqual_ByteByte in this version of IL_WBP_ThrallListItem.
    code = bytearray(b"\x07\0\0\0\0\x68" + struct.pack("<i", -60) + script[51:68] + b"\x24\x03\x16")
    for condition, _ in cases:
        code.extend(b"\x07\0\0\0\0" + condition)
    code.extend(b"\x04\x0b")  # no match
    for _, forward in cases:
        code.extend(forward)
    code.append(0x53)
    walk = kismet.Walker(code)
    walk.run()
    # Each arm is the two original assignments, graph call and return.
    targets = [walk.tops[len(cases)+1]] + walk.tops[len(cases)+2:-1:4]
    if len(targets) != len(cases)+1 or len(walk.jumps) != len(targets):
        raise ValueError("Unexpected Ironlight event shape")
    for (pos, _), target in zip(walk.jumps, targets):
        struct.pack_into("<I", code, pos, target)
    return struct.pack("<ii", walk.m, len(code)) + code


def patch(path, rows):
    blob = Path(path).read_bytes()
    if hashlib.sha256(blob).hexdigest() != WIDGET_SHA:
        raise ValueError("Unknown Ironlight resident widget. Recheck the schedule events before rebuilding.")
    scripts = {}
    for off, size, kind, name in rows:
        if name in ("mapStringToEnum", "ExecuteUbergraph_IL_WBP_ThrallListItem") or (
                "_OnSelectionChangedEvent__" in name and any("_"+part+"Box_" in name for part in ("Day","Night","Evening"))):
            (scripts[name],) = kismet.find_scripts(blob, off, off + size)
    # GetEnumeratorUserFriendlyName(IL_E_ThrallState, ...) and NotEqual_StriStri.
    friendly = scripts.pop("ExecuteUbergraph_IL_WBP_ThrallListItem")[3].d[1817:1827]
    different = scripts.pop("mapStringToEnum")[3].d[18:23]
    if len(scripts) != 3:
        raise ValueError("Expected three day periods")
    out = bytearray(blob)
    updated = []
    shift = 0
    for off, size, kind, name in sorted(rows):
        updated.append((off + shift, size, kind, name))
        if name in scripts:
            hdr, _, disk, walk = scripts[name]
            new = event(walk.d, friendly, different)
            out[hdr + shift:hdr + shift + 8 + disk] = new
            delta = len(new) - 8 - disk
            updated[-1] = (off + shift, size + delta, kind, name)
            shift += delta
    if [r[0] for r in rows] != sorted(r[0] for r in rows):
        raise ValueError("Unexpected export order")
    Path(path).write_bytes(out)
    return updated


def main(apply):
    with (ROOT / "all-mods-ftext.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    def identity(row):
        return row["namespace"], row["key"], locres.str_crc32(row["source"])
    # These separate Town Center pickers still have English-only logic.
    iron = [r for r in rows if "/Ironlight-Core/" in r["file"]]
    blocked = {identity(r) for r in iron if Path(r["file"]).name in
               {"IL_E_SelectionMode.uexp", "IL_E_ResourceType.uexp"}}
    daily = {identity(r) for r in iron if Path(r["file"]).name == "IL_E_ThrallState.uexp"}
    if len(daily) != len(STATES) or not blocked:
        sys.exit("Check the Ironlight localization inventory")
    path = ROOT / "Game/ru/Game.locres"
    version, before = locres.read(path)
    def key(e):
        return e.ns, e.key, e.src_hash
    after = [e for e in before if key(e) not in blocked]
    labels = [e.tr.strip().casefold() for e in after if key(e) in daily]
    if len(labels) != len(STATES) or len(set(labels)) != len(STATES) or not all(labels):
        sys.exit("Each activity needs its own non-empty Russian label")
    print("Ironlight daily activities:", len(labels), "unsafe target labels:", len(before)-len(after))
    if len(before) == len(after):
        return
    if not apply:
        sys.exit("Run with --apply to drop the translated identifiers")
    tmp = path.with_suffix(".tmp")
    locres.write(tmp, after, version)
    v, check = locres.read(tmp)
    if v != version or [e.tuple() for e in check] != [e.tuple() for e in after]:
        sys.exit("Ironlight translation verification failed")
    tmp.replace(path)


if __name__ == "__main__":
    main(sys.argv[1:] == ["--apply"])
