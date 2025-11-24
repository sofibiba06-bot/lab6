def scanner(qr):
    size = 21
    bits = []

    def read_bit(x, y):
        value = qr[y][x]
        if (x + y) % 2 == 0:
            value = 1 - value
        return str(value)

    x = size - 1
    y = size - 1
    direction_up = True

    while x > 0:
        if x == 6:
            x -= 1
        for i in range(size):
            y_pos = y - i if direction_up else i
            for dx in [0, -1]:
                px = x + dx
                py = y_pos
                if (px < 9 and py < 9) or (px > 11 and py < 9) or (px < 9 and py > 11):
                    continue
                bits.append(read_bit(px, py))
                if len(bits) == 76:
                    return decode_bits(bits)
        direction_up = not direction_up
        x -= 2

    return decode_bits(bits)


def decode_bits(bits):
    bits = ''.join(bits)
    length = int(bits[4:12], 2)
    message_bits = bits[12:12 + length * 8]
    chars = [chr(int(message_bits[i:i+8], 2)) for i in range(0, len(message_bits), 8)]
    return ''.join(chars)

if __name__ == "__main__":
    qrcode = [
        [1,1,1,1,1,1,1,0,1,0,1,1,1,0,1,1,1,1,1,1,1],
        [1,0,0,0,0,0,1,0,0,0,1,1,0,0,1,0,0,0,0,0,1],
        [1,0,1,1,1,0,1,0,0,1,1,1,1,0,1,0,1,1,1,0,1],
        [1,0,1,1,1,0,1,0,1,1,0,0,0,0,1,0,1,1,1,0,1],
        [1,0,1,1,1,0,1,0,0,0,1,0,1,0,1,0,1,1,1,0,1],
        [1,0,0,0,0,0,1,0,0,0,1,1,0,0,1,0,0,0,0,0,1],
        [1,1,1,1,1,1,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,0,1,1,1,0,1,1,1,0,0,1,0,0,0,1,0,0,1],
        [0,1,0,1,0,0,0,1,1,1,1,0,1,1,1,0,0,0,0,1,1],
        [0,0,1,0,1,1,1,1,0,1,0,0,0,1,0,0,1,1,1,1,1],
        [0,0,0,0,0,0,0,1,1,1,0,0,0,1,0,0,0,0,0,1,0],
        [1,0,1,1,0,0,1,1,1,1,0,0,0,1,0,0,1,0,0,0,0],
        [0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,1,0,0,1,1,0],
        [1,1,1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,1,1],
        [1,0,0,0,0,0,1,0,1,0,1,0,0,0,1,1,1,0,0,0,0],
        [1,0,1,1,1,0,1,0,1,1,0,0,0,1,1,1,0,0,0,1,1],
        [1,0,1,1,1,0,1,0,0,1,1,0,1,0,0,1,0,0,1,1,0],
        [1,0,1,1,1,0,1,0,1,1,0,0,0,0,0,0,1,0,1,0,1],
        [1,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,1,0,0,1,0],
        [1,1,1,1,1,1,1,0,0,1,1,0,1,1,0,1,0,0,0,1,1],
    ]
    print("Test 1:", scanner(qrcode))
    import copy
    qr2 = copy.deepcopy(qrcode)
    qr2[20][20] = 0
    print("Test 2:", scanner(qr2))
