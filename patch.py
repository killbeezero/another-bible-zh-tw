#!/usr/bin/env python3
"""Another Bible 繁體中文化 patcher (Windows / macOS / Linux, Python 3.6+, 不需安裝其他套件)

用法: python3 patch.py 原版ROM.gb          產生 GBC 配色版與一般版
      python3 patch.py 原版ROM.gb gbc      只產生 GBC 配色版
      python3 patch.py 原版ROM.gb gb       只產生一般版
"""
import os, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
VERSIONS = {
    'gbc': ('AnotherBible-zhTW-GBC-v1.3.bps', 'Another Bible (zh-TW) GBC v1.3.gbc'),
    'gb': ('AnotherBible-zhTW-GB-v1.3.bps', 'Another Bible (zh-TW) v1.3.gb'),
}


def apply_bps(patch, src):
    if patch[:4] != b'BPS1' or zlib.crc32(patch[:-4]) != int.from_bytes(patch[-4:], 'little'):
        raise ValueError('patch 檔損壞，請重新下載。')
    pos = 4

    def num():
        nonlocal pos
        value, shift = 0, 1
        while True:
            x = patch[pos]
            pos += 1
            value += (x & 127) * shift
            if x & 128:
                return value
            shift <<= 7
            value += shift

    def signed():
        n = num()
        return -(n >> 1) if n & 1 else n >> 1

    src_size, dst_size, meta = num(), num(), num()
    pos += meta
    if len(src) != src_size or zlib.crc32(src) != int.from_bytes(patch[-12:-8], 'little'):
        raise ValueError('ROM 不符：需要未修改的日版 Another Bible（%d bytes，CRC32 %08X）；'
                         '你的檔案是 %d bytes，CRC32 %08X。若是 zip 請先解壓縮。'
                         % (src_size, int.from_bytes(patch[-12:-8], 'little'), len(src), zlib.crc32(src)))
    out = bytearray()
    so = to = 0
    while pos < len(patch) - 12:
        n = num()
        mode, n = n & 3, (n >> 2) + 1
        if mode == 0:
            out += src[len(out):len(out) + n]
        elif mode == 1:
            out += patch[pos:pos + n]
            pos += n
        elif mode == 2:
            so += signed()
            out += src[so:so + n]
            so += n
        else:
            to += signed()
            for _ in range(n):
                out.append(out[to])
                to += 1
    if len(out) != dst_size or zlib.crc32(out) != int.from_bytes(patch[-8:-4], 'little'):
        raise ValueError('輸出檢查碼不符，未寫入檔案。')
    return bytes(out)


def main():
    args = sys.argv[1:]
    if not 1 <= len(args) <= 2 or (len(args) == 2 and args[1] not in VERSIONS):
        sys.exit(__doc__)
    try:
        with open(args[0], 'rb') as f:
            src = f.read()
        for key in args[1:] or VERSIONS:
            name, target = VERSIONS[key]
            with open(os.path.join(HERE, 'patches', name), 'rb') as f:
                data = apply_bps(f.read(), src)
            target = os.path.join(os.path.dirname(os.path.abspath(args[0])), target)
            with open(target, 'xb') as f:   # never overwrites an existing file
                f.write(data)
            print('完成:', target)
    except FileExistsError as e:
        sys.exit('檔案已存在，未覆寫: %s' % e.filename)
    except (OSError, ValueError) as e:
        sys.exit('錯誤: %s' % e)


if __name__ == '__main__':
    main()
