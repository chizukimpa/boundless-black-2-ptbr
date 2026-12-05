#!/usr/bin/env python3
"""Compatibilidade do Boundless Black 2 PT-BR com o Pokemon FullDex.

ROM:
  - troca o game code IMWE -> IREO;
  - recalcula o CRC do header (CRC-16/MODBUS).

EXE (FullDex 1.8.0):
  - troca a entrada IREO da tabela de ROMs de SaveMemType 6 (512 KB)
    para SaveMemType 7 (1 MB), para carregar o save criado no celular.

Uso:
  python tools/fulldex_fix.py --rom "Boundless Black 2 v1.0.9 PT-BR.nds"
  python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"
  python tools/fulldex_fix.py --rom "..." --exe "..." --check

Feche o FullDex antes de patchear o executavel.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import os
import shutil
import struct
import sys

ROM_CODE_OFF = 0x0C
LOGO_CRC_OFF = 0x15C
HEADER_CRC_OFF = 0x15E
LOGO_CRC_EXPECTED = 0xCF56

EXE_OLD = b"IREO\x00\x00\x00\x20\x06\x00\x00\x00"
EXE_NEW = b"IREO\x00\x00\x00\x20\x07\x00\x00\x00"
EXE_SAVE_OFF = 8  # dentro do padrao de 12 bytes


def crc16_modbus(data: bytes) -> int:
    """CRC-16/MODBUS: polinomio 0xA001 refletido, init 0xFFFF, sem XOR final."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
            crc &= 0xFFFF
    return crc


def _u16(data: bytes, offset: int) -> int:
    return struct.unpack_from("<H", data, offset)[0]


def _backup_path(path: str, suffix: str, backup_dir: str | None) -> str:
    name = os.path.basename(path) + suffix
    if backup_dir:
        os.makedirs(backup_dir, exist_ok=True)
        return os.path.join(backup_dir, name)
    return path + suffix


def _make_backup(path: str, suffix: str, backup_dir: str | None) -> str:
    dst = _backup_path(path, suffix, backup_dir)
    if os.path.exists(dst):
        return dst
    shutil.copy2(path, dst)
    return dst


def _make_header_backup(path: str, backup_dir: str | None) -> str:
    """Salva so os primeiros 512 bytes (header), nao a ROM inteira."""
    dst = _backup_path(path, ".header.bak", backup_dir)
    if os.path.exists(dst):
        return dst
    with open(path, "rb") as src:
        header = src.read(0x200)
    if len(header) < 0x200:
        raise ValueError("nao foi possivel ler o header da ROM")
    with open(dst, "wb") as out:
        out.write(header)
    return dst


def rom_status(path: str) -> dict:
    with open(path, "rb") as f:
        header = f.read(0x200)
    if len(header) < 0x200:
        raise ValueError("o arquivo tem menos de 512 bytes; nao parece uma ROM de NDS")

    code = header[ROM_CODE_OFF:ROM_CODE_OFF + 4]
    logo = _u16(header, LOGO_CRC_OFF)
    stored = _u16(header, HEADER_CRC_OFF)
    calc = crc16_modbus(header[:HEADER_CRC_OFF])
    return {
        "code": code,
        "logo": logo,
        "stored_crc": stored,
        "calc_crc": calc,
        "crc_ok": stored == calc,
        "logo_ok": logo == LOGO_CRC_EXPECTED,
    }


def print_rom_status(path: str) -> dict:
    st = rom_status(path)
    print(f"ROM: {path}")
    print(f"  Game code: {st['code'].decode('ascii', 'replace')}")
    print(f"  CRC do logo: {st['logo']:04X} ({'valido' if st['logo_ok'] else 'INVALIDO'})")
    print(f"  CRC do header: {st['stored_crc']:04X} "
          f"({'valido' if st['crc_ok'] else 'invalido, calculado ' + format(st['calc_crc'], '04X')})")
    return st


def patch_rom(path: str, check: bool = False, backup_dir: str | None = None) -> int:
    st = print_rom_status(path)

    if not st["logo_ok"]:
        print("ERRO: o CRC do logo nao e CF56. O header nao parece de uma ROM NDS valida.")
        return 2

    if st["code"] == b"IREO" and st["crc_ok"]:
        print("Nada a fazer: o header ja esta IREO com CRC valido.")
        return 0

    if st["code"] not in (b"IMWE", b"IREO"):
        print(f"ERRO: game code inesperado {st['code']!r}; esperava IMWE ou IREO.")
        return 2

    if check:
        print("Check: seria necessario corrigir o header.")
        return 1

    backup = _make_header_backup(path, backup_dir)
    print(f"Backup do header: {backup}")

    with open(path, "r+b") as f:
        header = bytearray(f.read(0x200))
        header[ROM_CODE_OFF:ROM_CODE_OFF + 4] = b"IREO"
        crc = crc16_modbus(header[:HEADER_CRC_OFF])
        header[HEADER_CRC_OFF:HEADER_CRC_OFF + 2] = struct.pack("<H", crc)
        f.seek(0)
        f.write(header)
        f.flush()
        os.fsync(f.fileno())

    st2 = print_rom_status(path)
    if st2["code"] == b"IREO" and st2["crc_ok"]:
        print("OK: header corrigido para IREO.")
        return 0
    print("ERRO: a verificacao depois da escrita falhou.")
    return 2


def exe_status(path: str) -> dict:
    with open(path, "rb") as f:
        data = f.read()
    return {
        "old": data.count(EXE_OLD),
        "new": data.count(EXE_NEW),
        "size": len(data),
    }


def print_exe_status(path: str) -> dict:
    st = exe_status(path)
    print(f"EXE: {path}")
    if st["new"] == 1 and st["old"] == 0:
        print("  Entrada IREO: SaveMemType 7 (1 MB) - ja patcheado.")
    elif st["old"] == 1 and st["new"] == 0:
        print("  Entrada IREO: SaveMemType 6 (512 KB) - precisa do patch.")
    else:
        print(f"  Entrada IREO nao reconhecida (padroes: 06={st['old']}, 07={st['new']}).")
    return st


def patch_exe(path: str, check: bool = False, backup_dir: str | None = None) -> int:
    st = print_exe_status(path)

    if st["new"] == 1 and st["old"] == 0:
        print("Nada a fazer: a entrada IREO ja usa 1 MB.")
        return 0

    if not (st["old"] == 1 and st["new"] == 0):
        print("ERRO: padrao da entrada IREO nao encontrado de forma unica.")
        print("      Este patch foi feito para o FullDex 1.8.0; outra versao pode ter mudado.")
        return 2

    if check:
        print("Check: seria necessario aplicar o patch do executavel.")
        return 1

    backup = _make_backup(path, ".bak-antes-save-1mb", backup_dir)
    print(f"Backup do executavel: {backup}")

    try:
        with open(path, "r+b") as f:
            data = f.read()
            off = data.find(EXE_OLD)
            f.seek(off + EXE_SAVE_OFF)
            f.write(b"\x07\x00\x00\x00")
            f.flush()
            os.fsync(f.fileno())
    except PermissionError:
        print("ERRO: nao foi possivel escrever no executavel. Feche o FullDex e tente de novo.")
        return 2

    st2 = print_exe_status(path)
    if st2["new"] == 1 and st2["old"] == 0:
        print("OK: entrada IREO agora usa SaveMemType 7 (1 MB).")
        return 0
    print("ERRO: a verificacao depois da escrita falhou.")
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Corrige o header da ROM e o save de 1 MB no FullDex 1.8.0."
    )
    parser.add_argument("--rom", help="caminho da ROM PT-BR")
    parser.add_argument("--exe", help="caminho do Pokemon Fulldex.exe")
    parser.add_argument("--check", action="store_true", help="apenas verifica, nao altera")
    parser.add_argument("--backup-dir", help="pasta para os backups (padrao: ao lado do arquivo)")
    args = parser.parse_args(argv)

    if not args.rom and not args.exe:
        parser.error("informe --rom e/ou --exe")

    rc = 0
    if args.rom:
        rc = max(rc, patch_rom(args.rom, args.check, args.backup_dir))
    if args.exe:
        rc = max(rc, patch_exe(args.exe, args.check, args.backup_dir))
    return rc


if __name__ == "__main__":
    sys.exit(main())
