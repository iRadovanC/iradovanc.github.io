"""Resize the embedded FBX textures for web delivery without altering the rig."""

import io
import struct
import sys
from pathlib import Path

from PIL import Image, UnidentifiedImageError


def optimize(data):
    version = struct.unpack_from("<I", data, 23)[0]
    header = struct.Struct("<QQQB" if version >= 7500 else "<IIIB")
    output = bytearray(data[:27])
    sizes = {b"Y": 2, b"C": 1, b"I": 4, b"F": 4, b"D": 8, b"L": 8}

    def node(offset):
        end, count, size, name_size = header.unpack_from(data, offset)
        if end == 0:
            output.extend(data[offset:offset + header.size])
            return offset + header.size
        start = offset + header.size
        name = data[start:start + name_size]
        start += name_size
        position = len(output)
        output.extend(bytes(header.size))
        output.extend(name)
        props_start = len(output)
        cursor = start
        if name == b"Content":
            for _ in range(count):
                tag = data[cursor:cursor + 1]
                cursor += 1
                output.extend(tag)
                if tag in (b"R", b"S"):
                    length = struct.unpack_from("<I", data, cursor)[0]
                    cursor += 4
                    payload = data[cursor:cursor + length]
                    cursor += length
                    if tag == b"R" and payload:
                        try:
                            with Image.open(io.BytesIO(payload)) as image:
                                image.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
                                target = io.BytesIO()
                                options = {"quality": 89} if image.format == "JPEG" else {"compress_level": 8}
                                image.save(target, format=image.format, **options)
                                payload = min((payload, target.getvalue()), key=len)
                        except UnidentifiedImageError:
                            pass
                    output.extend(struct.pack("<I", len(payload)))
                    output.extend(payload)
                else:
                    length = sizes.get(tag)
                    if length is None:
                        length = 12 + struct.unpack_from("<I", data, cursor + 8)[0]
                    output.extend(data[cursor:cursor + length])
                    cursor += length
            if cursor != start + size:
                raise ValueError("Invalid FBX property size")
        else:
            cursor += size
            output.extend(data[start:cursor])
        property_size = len(output) - props_start
        while cursor < end:
            cursor = node(cursor)
        header.pack_into(output, position, len(output), count, property_size, name_size)
        return end

    cursor = 27
    while any(data[cursor:cursor + header.size]):
        cursor = node(cursor)
    output.extend(data[cursor:])
    return output


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    destination.write_bytes(optimize(source.read_bytes()))
