"""Neural Object Fabric: graph-addressed, path-free public object API.

Research prototype backed by host memory. No filesystem, DMA or GPU driver.
"""
from dataclasses import dataclass, field
from hashlib import sha256
from typing import Dict, Tuple

KINDS = frozenset({"parameter", "activation", "context", "knowledge",
                   "training", "checkpoint"})
TIERS = frozenset({"RAM", "VRAM", "NVME"})

@dataclass(frozen=True)
class Handle:
    identity: str
    version: int

@dataclass
class Record:
    kind: str
    payload: bytes
    version: int
    tier: str
    dependencies: Tuple[str, ...] = ()
    digest: str = ""
    readers: int = 0

@dataclass
class Fabric:
    objects: Dict[str, Record] = field(default_factory=dict)
    next_id: int = 1

    def create(self, kind: str, payload: bytes, *, tier="RAM",
               dependencies=()) -> Handle:
        if kind not in KINDS or tier not in TIERS or not isinstance(payload, bytes):
            raise ValueError("invalid object")
        deps = tuple(dependencies)
        if any(not isinstance(d, Handle) or
               d.identity not in self.objects or
               self.objects[d.identity].version != d.version for d in deps):
            raise ValueError("invalid dependency")
        identity = f"nobj:{self.next_id:016x}"
        self.next_id += 1
        self.objects[identity] = Record(kind, payload, 1, tier,
            tuple(d.identity for d in deps), sha256(payload).hexdigest())
        return Handle(identity, 1)

    def read(self, handle: Handle) -> bytes:
        record = self._current(handle)
        if sha256(record.payload).hexdigest() != record.digest:
            raise ValueError("integrity failure")
        return record.payload

    def _current(self, handle: Handle) -> Record:
        if not isinstance(handle, Handle):
            raise ValueError("invalid handle")
        record = self.objects.get(handle.identity)
        if record is None or record.version != handle.version:
            raise ValueError("stale or unknown handle")
        return record

    def relocate(self, handle: Handle, tier: str) -> Handle:
        if tier not in TIERS:
            raise ValueError("invalid tier")
        record = self._current(handle)
        record.tier = tier  # Metadata only: no physical data movement.
        return handle

    def replace(self, handle: Handle, payload: bytes) -> Handle:
        record = self._current(handle)
        if not isinstance(payload, bytes) or record.kind == "checkpoint":
            raise ValueError("invalid replacement")
        record.payload = payload
        record.digest = sha256(payload).hexdigest()
        record.version += 1
        return Handle(handle.identity, record.version)

    def checkpoint(self, handles) -> Handle:
        refs = tuple(handles)
        for handle in refs:
            self.read(handle)
        # Snapshot captures content and metadata, not just mutable handles.
        data = b"".join(len(self.read(h)).to_bytes(8, "big") +
                        self.read(h) for h in refs)
        return self.create("checkpoint", data, tier="NVME",
                           dependencies=refs)
