"""Minimal, memory-friendly NDS ROM reader/writer.

Reads the header, FAT and FNT from disk; reads individual files on demand.
Writes a patched ROM by copying the original in chunks and updating/appending
files + FAT entries. Avoids loading the whole ROM into RAM.
"""
import struct, os, shutil

class Folder:
    def __init__(self):
        self.folders = []   # (name, Folder)
        self.files = []     # names
        self.first_id = 0

    def id_of(self, path):
        parts = [p for p in path.replace('\\', '/').split('/') if p]
        f = self
        for p in parts[:-1]:
            f = next((sf for n, sf in f.folders if n == p), None)
            if f is None:
                return None
        if parts[-1] in f.files:
            return f.first_id + f.files.index(parts[-1])
        return None


class Rom:
    def __init__(self, path):
        self.path = path
        self.size = os.path.getsize(path)
        with open(path, 'rb') as fh:
            self.header = bytearray(fh.read(0x200))
        h = self.header
        self.arm9_off = struct.unpack_from('<I', h, 0x20)[0]
        self.arm9_size = struct.unpack_from('<I', h, 0x2C)[0]
        self.arm7_off = struct.unpack_from('<I', h, 0x30)[0]
        self.arm7_size = struct.unpack_from('<I', h, 0x3C)[0]
        self.fnt_off = struct.unpack_from('<I', h, 0x40)[0]
        self.fnt_size = struct.unpack_from('<I', h, 0x44)[0]
        self.fat_off = struct.unpack_from('<I', h, 0x48)[0]
        self.fat_size = struct.unpack_from('<I', h, 0x4C)[0]
        self.ov9_off = struct.unpack_from('<I', h, 0x50)[0]
        self.ov9_size = struct.unpack_from('<I', h, 0x54)[0]
        self.ov7_off = struct.unpack_from('<I', h, 0x58)[0]
        self.ov7_size = struct.unpack_from('<I', h, 0x5C)[0]
        self.banner_off = struct.unpack_from('<I', h, 0x68)[0]
        with open(path, 'rb') as fh:
            fh.seek(self.fat_off)
            fat = fh.read(self.fat_size)
            self.fat = [struct.unpack_from('<II', fat, i) for i in range(0, len(fat), 8)]
            fh.seek(self.fnt_off)
            fnt = fh.read(self.fnt_size)
        self.fnt_data = fnt
        self.root = self._parse_folder(0xF000, set())
        self.num_files = len(self.fat)

    def _parse_folder(self, dir_id, seen):
        if dir_id in seen:
            raise ValueError('cyclic FNT')
        seen = seen | {dir_id}
        fnt = self.fnt_data
        entry_off = 8 * (dir_id & 0xFFF)
        sub_off, first_id = struct.unpack_from('<IH', fnt, entry_off)
        folder = Folder()
        folder.first_id = first_id
        pos = sub_off
        while pos < len(fnt):
            t = fnt[pos]
            if t == 0:
                break
            if t & 0x80:
                ln = t & 0x7F
                name = fnt[pos+1:pos+1+ln].decode('ascii', 'replace')
                sub_id = struct.unpack_from('<H', fnt, pos+1+ln)[0]
                folder.folders.append((name, self._parse_folder(sub_id, seen)))
                pos += 1 + ln + 2
            else:
                ln = t
                folder.files.append(fnt[pos+1:pos+1+ln].decode('ascii', 'replace'))
                pos += 1 + ln
        return folder

    def read(self, fid):
        start, end = self.fat[fid]
        with open(self.path, 'rb') as fh:
            fh.seek(start)
            return fh.read(end - start)

    def max_end(self):
        return max(e for s, e in self.fat)

    def gaps(self):
        used = sorted((s, e) for s, e in self.fat)
        gaps = []
        prev = 0
        for s, e in used:
            if s > prev:
                gaps.append((prev, s - prev))
            prev = max(prev, e)
        if self.size > prev:
            gaps.append((prev, self.size - prev))
        return gaps

    def write_patched(self, out_path, replacements, verbose=False):
        """replacements: dict fid -> bytes. Writes out_path."""
        fat = list(self.fat)
        placements = {}
        pending = []
        for fid, data in replacements.items():
            old_start, old_end = fat[fid]
            if len(data) <= old_end - old_start:
                placements[fid] = (old_start, len(data))
            else:
                pending.append((fid, data))
        occupied = list(fat)
        for fid, (start, length) in placements.items():
            occupied[fid] = (start, start + length)
        intervals = sorted(occupied)
        free = []
        prev = 0
        for s, e in intervals:
            if s > prev:
                free.append([prev, s - prev])
            prev = max(prev, e)
        if self.size > prev:
            free.append([prev, self.size - prev])
        append_at = max(self.max_end(), max((e for s, e in occupied), default=0))
        append_at = (append_at + 3) & ~3
        for fid, data in sorted(pending, key=lambda kv: -len(kv[1])):
            need = len(data)
            placed = False
            for g in free:
                if g[1] >= need:
                    placements[fid] = (g[0], need)
                    g[0] += (need + 3) & ~3
                    g[1] -= (need + 3) & ~3
                    placed = True
                    break
            if not placed:
                placements[fid] = (append_at, need)
                append_at += (need + 3) & ~3
        new_size = max(self.size, append_at)
        with open(self.path, 'rb') as src, open(out_path, 'wb') as dst:
            shutil.copyfileobj(src, dst, 1024*1024)
            cur = os.path.getsize(out_path)
            if new_size > cur:
                dst.seek(new_size - 1)
                dst.write(b'\xff')
            for fid, data in replacements.items():
                start, length = placements[fid]
                dst.seek(start)
                dst.write(data)
                if length > len(data):
                    dst.write(b'\xff' * (length - len(data)))
            for fid, (start, length) in placements.items():
                fat[fid] = (start, start + length)
            fat_bytes = b''.join(struct.pack('<II', s, e) for s, e in fat)
            dst.seek(self.fat_off)
            dst.write(fat_bytes)
        return new_size, placements
