#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GOLDEN ARMY ETERNAL / FOREVER ENGINE v3.1
Recoverable continuous segment renderer with verified media, hash-chained ledger,
checkpoint reconstruction, and bounded active storage.
"Forever" means resumable logical continuity, not infinite physical storage.
"""
from __future__ import annotations
import argparse, datetime, hashlib, json, math, os, shutil, signal, subprocess, tempfile, time
from dataclasses import asdict, dataclass
from pathlib import Path

VERSION = "3.1"
COPYRIGHT = "© 2026 Hamilton Brandon / Golden Army Protocol - All Rights Reserved"
PROJECT = "The Nexus Generation: GaiaSSoul"
SERIES = "The Nexus of Gaia"
IP_ID = "137451921129154222|040592|433855274"
PHASES = ["IGNITION", "AWAKENING", "COHERENCE", "EXPANSION", "CONVERGENCE", "ASCENSION", "RESONANCE", "SYNTHESIS", "GUARDIAN", "TRANSMISSION", "GENESIS", "RETURN"]
ZERO_HASH = "0" * 64

def utc_now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def atomic_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="." + path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(json.dumps(value, indent=2, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
        try:
            dfd = os.open(path.parent, os.O_DIRECTORY)
            try: os.fsync(dfd)
            finally: os.close(dfd)
        except (AttributeError, OSError):
            pass
    except Exception:
        try: os.unlink(tmp)
        except OSError: pass
        raise

def append_fsynced(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(canonical(value) + "\n")
        stream.flush()
        os.fsync(stream.fileno())

@dataclass
class State:
    logical_time: float = 0.0
    iteration: int = 0
    phase: str = "IGNITION"
    energy: float = 0.15
    coherence: float = 0.25
    population: int = 144
    branch: str = "main"
    version: str = VERSION
    events_applied: int = 0

    def evolve(self, seconds: int):
        self.logical_time += seconds
        self.iteration += 1
        self.energy = 0.5 + 0.5 * math.sin(self.logical_time / 17)
        self.coherence = 0.5 + 0.5 * math.cos(self.logical_time / 23)
        self.population = 144 + int(32 * abs(math.sin(self.logical_time / 31)))
        self.phase = PHASES[self.iteration % len(PHASES)]
        self.version = VERSION

class ForeverEngine:
    def __init__(self, root: Path, width: int, height: int, fps: int, duration: int, max_active: int, crf: int, max_errors: int = 10):
        if width < 64 or height < 64 or width % 2 or height % 2:
            raise ValueError("width and height must be even integers >= 64 for yuv420p")
        if not 1 <= fps <= 120: raise ValueError("fps must be between 1 and 120")
        if not 1 <= duration <= 3600: raise ValueError("segment duration must be 1..3600 seconds")
        if max_active < 1: raise ValueError("max-active must be >= 1")
        if not 0 <= crf <= 51: raise ValueError("CRF must be 0..51")
        if max_errors < 1: raise ValueError("max-errors must be >= 1")
        self.root, self.width, self.height = root, width, height
        self.fps, self.duration, self.max_active, self.crf = fps, duration, max_active, crf
        self.max_errors, self.running = max_errors, True
        for folder in ("active", "archive", "ledger", "state", "manifests", "events", "staging"):
            (root / folder).mkdir(parents=True, exist_ok=True)
        self.ledger = root / "ledger/segments.jsonl"
        self.checkpoint = root / "state/checkpoint.json"
        self.state = self.recover()
        signal.signal(signal.SIGINT, self.stop)
        signal.signal(signal.SIGTERM, self.stop)

    def stop(self, *_):
        self.running = False

    def event(self, kind, payload):
        append_fsynced(self.root / "events/runtime.jsonl", {"ts_utc": utc_now(), "kind": kind, "payload": payload})

    def segment_path(self, sid):
        for folder in ("active", "archive"):
            p = self.root / folder / (sid + ".mp4")
            if p.is_file(): return p
        return None

    def recover(self):
        state, parent, seen = State(), ZERO_HASH, set()
        if self.ledger.exists():
            with self.ledger.open(encoding="utf-8") as stream:
                for number, line in enumerate(stream, 1):
                    if not line.strip(): continue
                    try: rec = json.loads(line)
                    except json.JSONDecodeError as exc: raise RuntimeError(f"ledger JSON corruption at line {number}") from exc
                    claimed = rec.pop("record_hash", None)
                    if rec.get("parent_hash") != parent or hashlib.sha256(canonical(rec).encode()).hexdigest() != claimed:
                        raise RuntimeError(f"ledger hash-chain verification failed at line {number}")
                    media = self.segment_path(rec["segment_id"])
                    manifest = self.root / "manifests" / (rec["segment_id"] + ".json")
                    if media is None or digest_file(media) != rec["media_sha256"]:
                        raise RuntimeError(f"missing or corrupt media for {rec['segment_id']}")
                    if not manifest.is_file(): raise RuntimeError(f"missing manifest for {rec['segment_id']}")
                    m = json.loads(manifest.read_text(encoding="utf-8"))
                    if m.get("record_hash") != claimed or m.get("media_sha256") != rec["media_sha256"]:
                        raise RuntimeError(f"manifest mismatch for {rec['segment_id']}")
                    state = State(**rec["state_after"])
                    parent, _ = claimed, seen.add(rec["segment_id"])
        atomic_json(self.checkpoint, {"schema":"forever.checkpoint.v2","state":asdict(state),"ledger_head":parent,"recovered_at_utc":utc_now()})
        return state

    def segment_id(self):
        raw = f"{self.state.branch}|{self.state.iteration}|{self.state.logical_time:.6f}|{VERSION}"
        return hashlib.sha256(raw.encode()).hexdigest()[:24]

    def render(self, sid):
        try:
            from PIL import Image, ImageDraw, ImageFilter
        except ImportError as exc:
            raise RuntimeError("Pillow is required: python -m pip install Pillow") from exc
        out = self.root / "staging" / (sid + ".mp4")
        with tempfile.TemporaryDirectory(prefix="gaia_frames_") as td:
            frame_dir = Path(td)
            cx, cy = self.width / 2, self.height / 2
            for i in range(self.duration * self.fps):
                t = self.state.logical_time + i / self.fps
                im = Image.new("RGB", (self.width, self.height), (3, 4, 10))
                draw = ImageDraw.Draw(im)
                for k in range(80):
                    angle = k * 2.399963 + t * 0.03
                    radius = 35 + (k / 80) ** 1.6 * min(self.width, self.height) * 0.52
                    x, y = cx + math.cos(angle) * radius, cy + math.sin(angle) * radius * 0.56
                    q = int(70 + 150 * (k % 11) / 11)
                    draw.ellipse((x-2,y-2,x+2,y+2), fill=(q,q//2,24))
                for k in range(12):
                    angle = t * (0.1 + k * 0.006) + k * 0.52
                    rx, ry = 90 + k * 28, 50 + k * 16
                    x, y, radius = cx + math.cos(angle)*rx, cy + math.sin(angle)*ry, 7 + k % 4
                    draw.ellipse((x-radius,y-radius,x+radius,y+radius), fill=(220,170,65))
                pulse = 28 + 18 * (0.5 + 0.5 * math.sin(t * 1.7))
                for z in range(8, 0, -1):
                    radius, value = pulse * z / 8, 220 - z * 16
                    draw.ellipse((cx-radius,cy-radius,cx+radius,cy+radius), fill=(value,value,45))
                draw.text((24,20), f"GOLDEN ARMY // {self.state.phase}", fill=(238,204,96))
                draw.text((24,44), f"T={t:012.3f} I={self.state.iteration:08d} B={self.state.branch}", fill=(190,190,175))
                im.filter(ImageFilter.GaussianBlur(0.35)).save(frame_dir / f"{i:06d}.png")
            subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-framerate",str(self.fps),"-i",str(frame_dir/"%06d.png"),"-c:v","libx264","-preset","medium","-crf",str(self.crf),"-pix_fmt","yuv420p","-movflags","+faststart",str(out)], check=True)
        if not out.is_file() or out.stat().st_size == 0: raise RuntimeError("FFmpeg produced an empty output")
        probe = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=codec_name,width,height,r_frame_rate","-show_entries","format=duration","-of","json",str(out)],check=True,capture_output=True,text=True)
        info = json.loads(probe.stdout)
        streams = info.get("streams", [])
        if not streams: raise RuntimeError("ffprobe found no video stream")
        video = streams[0]
        if video.get("codec_name") != "h264" or video.get("width") != self.width or video.get("height") != self.height:
            raise RuntimeError("encoded video properties do not match requested output")
        actual = float(info.get("format", {}).get("duration", 0))
        if actual < self.duration * 0.98: raise RuntimeError(f"encoded duration too short: {actual}")
        return out, {"codec":video["codec_name"],"width":video["width"],"height":video["height"],"duration_seconds":actual,"ffprobe_verified":True}

    def commit(self, sid):
        before = State(**asdict(self.state))
        staged, media_check = self.render(sid)
        media_hash, media_bytes = digest_file(staged), staged.stat().st_size
        destination = self.root / "active" / (sid + ".mp4")
        os.replace(staged, destination)
        after = State(**asdict(before))
        after.evolve(self.duration)
        parent = ZERO_HASH
        if self.ledger.exists():
            lines = [line for line in self.ledger.read_text(encoding="utf-8").splitlines() if line.strip()]
            if lines: parent = json.loads(lines[-1])["record_hash"]
        record = {"schema":"golden-army.segment.v2","segment_id":sid,"media_sha256":media_hash,"bytes":media_bytes,"logical_start":before.logical_time,"logical_end":after.logical_time,"iteration":before.iteration,"engine_version":VERSION,"media_check":media_check,"state_before":asdict(before),"state_after":asdict(after),"parent_hash":parent,"committed_at_utc":utc_now()}
        record_hash = hashlib.sha256(canonical(record).encode()).hexdigest()
        manifest = {**record,"record_hash":record_hash,"copyright":COPYRIGHT,"project":PROJECT,"series":SERIES,"ip_id":IP_ID}
        atomic_json(self.root / "manifests" / (sid + ".json"), manifest)
        append_fsynced(self.ledger, {**record,"record_hash":record_hash})
        self.state = after
        atomic_json(self.checkpoint, {"schema":"forever.checkpoint.v2","state":asdict(after),"ledger_head":record_hash,"last_segment":sid,"saved_at_utc":utc_now()})
        try: self.event("SEGMENT_COMMIT", {"segment_id":sid,"record_hash":record_hash,"media_sha256":media_hash})
        except OSError: pass
        self.rotate()
        return record_hash

    def rotate(self):
        active = sorted((self.root / "active").glob("*.mp4"), key=lambda p:p.stat().st_mtime)
        while len(active) > self.max_active:
            old = active.pop(0)
            os.replace(old, self.root / "archive" / old.name)

    def run(self, count=-1, sleep_seconds=0):
        completed, failures = 0, 0
        while self.running and (count < 0 or completed < count):
            sid = self.segment_id()
            try:
                self.event("SEGMENT_START", {"segment_id":sid})
                self.commit(sid)
                completed, failures = completed + 1, 0
            except Exception as exc:
                failures += 1
                try: self.event("SEGMENT_ERROR", {"segment_id":sid,"error":repr(exc),"failure_count":failures})
                except OSError: pass
                if failures >= self.max_errors: raise RuntimeError(f"stopping after {failures} consecutive segment failures") from exc
                time.sleep(min(30.0, max(0.5, 0.5 * (2 ** min(failures - 1, 6)))))
                continue
            if sleep_seconds: time.sleep(sleep_seconds)
        return completed

def main():
    parser = argparse.ArgumentParser(description="Recoverable Golden Army Forever renderer")
    parser.add_argument("--root", default="./golden_army_runtime")
    parser.add_argument("--segments", type=int, default=-1)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--segment-seconds", type=int, default=10)
    parser.add_argument("--max-active", type=int, default=6)
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--sleep", type=float, default=0)
    parser.add_argument("--max-errors", type=int, default=10)
    args = parser.parse_args()
    if args.segments < -1: parser.error("--segments must be -1 (continuous) or >= 0")
    if args.sleep < 0: parser.error("--sleep must be >= 0")
    engine = ForeverEngine(Path(args.root).resolve(), args.width, args.height, args.fps, args.segment_seconds, args.max_active, args.crf, args.max_errors)
    done = engine.run(args.segments, args.sleep)
    print(json.dumps({"status":"STOPPED" if not engine.running else "COMPLETED","segments_completed":done,"iteration":engine.state.iteration,"logical_time":engine.state.logical_time,"root":str(engine.root)}, sort_keys=True))

if __name__ == "__main__":
    main()
