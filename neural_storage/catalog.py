"""HNFS research object catalog. Host-side prototype, not a filesystem driver."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import json
import os
import tempfile

@dataclass(frozen=True)
class ObjectRef:
    digest: str
    size: int

class Catalog:
    def __init__(self, root):
        self.root = Path(root)
        self.objects = self.root / "objects"
        self.snapshots = self.root / "snapshots"
        self.objects.mkdir(parents=True, exist_ok=True)
        self.snapshots.mkdir(parents=True, exist_ok=True)

    def put(self, data: bytes) -> ObjectRef:
        if not isinstance(data, bytes):
            raise TypeError("expected bytes")
        digest = sha256(data).hexdigest()
        target = self.objects / digest
        if not target.exists():
            fd, temp = tempfile.mkstemp(dir=self.objects)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(data)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temp, target)
            finally:
                if os.path.exists(temp):
                    os.unlink(temp)
        return ObjectRef(digest, len(data))

    def get(self, ref: ObjectRef) -> bytes:
        if len(ref.digest) != 64 or any(c not in "0123456789abcdef" for c in ref.digest):
            raise ValueError("invalid digest")
        try:
            data = (self.objects / ref.digest).read_bytes()
        except FileNotFoundError as exc:
            raise ValueError("missing object") from exc
        if sha256(data).hexdigest() != ref.digest or len(data) != ref.size:
            raise ValueError("corrupted object")
        return data

    def snapshot(self, name: str, refs: dict) -> Path:
        if not name or not all(c.isalnum() or c in "-_" for c in name):
            raise ValueError("invalid snapshot name")
        if not isinstance(refs, dict) or not all(isinstance(v, ObjectRef) for v in refs.values()):
            raise ValueError("invalid references")
        for ref in refs.values():
            self.get(ref)
        target = self.snapshots / (name + ".json")
        payload = json.dumps({k: vars(v) for k, v in refs.items()}, sort_keys=True).encode()
        # Immutable snapshots: exclusive create prevents accidental overwrite.
        with target.open("xb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        return target
