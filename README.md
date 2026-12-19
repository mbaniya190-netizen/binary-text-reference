# Binary, ASCII and Text Encoding: A Practical Reference

A small, plain-English reference for converting between **binary, text, decimal, hexadecimal and octal**, with worked examples, an ASCII table, and short code snippets in Python and JavaScript.

If you have ever looked at `01001000 01101001` and wondered how it becomes "Hi", this repository walks through it step by step.

## Contents

| File | What it is |
|------|------------|
| [`ascii-binary-cheatsheet.md`](ascii-binary-cheatsheet.md) | Full printable ASCII table (32-126) in binary, decimal, hex and octal |
| [`examples/binary_text.py`](examples/binary_text.py) | Python text <-> binary converter (UTF-8 aware) |
| [`examples/binary_text.js`](examples/binary_text.js) | The same idea in JavaScript (browser or Node.js) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to suggest corrections or additions |

## How binary represents text

Computers store everything as bits (0 or 1). A group of 8 bits is a **byte**, which can hold 256 different values (0-255). A text encoding is simply an agreement about which number stands for which character.

**ASCII** is the classic agreement: it maps the numbers 0-127 to letters, digits, punctuation and control codes. In 8-bit form, standard ASCII always starts with a leading `0`.

### Worked example: "Hi" to binary

1. Look up each character's ASCII number: `H` = 72, `i` = 105
2. Convert each number to 8-bit binary:
   - 72 = 64 + 8 -> `01001000`
   - 105 = 64 + 32 + 8 + 1 -> `01101001`
3. Join the bytes: `01001000 01101001`

### Worked example: binary to text

Decode `01000010 01101001 01110100`:

| Binary | Decimal | Character |
|:------:|:-------:|:---------:|
| `01000010` | 66 | `B` |
| `01101001` | 105 | `i` |
| `01110100` | 116 | `t` |

Result: **Bit**

### Place values in one byte

| Bit position | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|:------------:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

Add up the values wherever there is a `1`. For `01000001`: 64 + 1 = 65 = `A`.

> **Handy pattern:** uppercase and lowercase letters differ by exactly one bit (value 32). `A` is `01000001`, `a` is `01100001`.

## Quick ASCII reference

### Digits

| Char | Decimal | Binary (8-bit) | Hex | Octal |
|:----:|:-------:|:--------------:|:---:|:-----:|
| `0` | 48 | `00110000` | `30` | `060` |
| `1` | 49 | `00110001` | `31` | `061` |
| `2` | 50 | `00110010` | `32` | `062` |
| `3` | 51 | `00110011` | `33` | `063` |
| `4` | 52 | `00110100` | `34` | `064` |
| `5` | 53 | `00110101` | `35` | `065` |
| `6` | 54 | `00110110` | `36` | `066` |
| `7` | 55 | `00110111` | `37` | `067` |
| `8` | 56 | `00111000` | `38` | `070` |
| `9` | 57 | `00111001` | `39` | `071` |

### Uppercase letters

| Char | Decimal | Binary (8-bit) | Hex | Octal |
|:----:|:-------:|:--------------:|:---:|:-----:|
| `A` | 65 | `01000001` | `41` | `101` |
| `B` | 66 | `01000010` | `42` | `102` |
| `C` | 67 | `01000011` | `43` | `103` |
| `D` | 68 | `01000100` | `44` | `104` |
| `E` | 69 | `01000101` | `45` | `105` |
| `F` | 70 | `01000110` | `46` | `106` |
| `G` | 71 | `01000111` | `47` | `107` |
| `H` | 72 | `01001000` | `48` | `110` |
| `I` | 73 | `01001001` | `49` | `111` |
| `J` | 74 | `01001010` | `4A` | `112` |
| `K` | 75 | `01001011` | `4B` | `113` |
| `L` | 76 | `01001100` | `4C` | `114` |
| `M` | 77 | `01001101` | `4D` | `115` |
| `N` | 78 | `01001110` | `4E` | `116` |
| `O` | 79 | `01001111` | `4F` | `117` |
| `P` | 80 | `01010000` | `50` | `120` |
| `Q` | 81 | `01010001` | `51` | `121` |
| `R` | 82 | `01010010` | `52` | `122` |
| `S` | 83 | `01010011` | `53` | `123` |
| `T` | 84 | `01010100` | `54` | `124` |
| `U` | 85 | `01010101` | `55` | `125` |
| `V` | 86 | `01010110` | `56` | `126` |
| `W` | 87 | `01010111` | `57` | `127` |
| `X` | 88 | `01011000` | `58` | `130` |
| `Y` | 89 | `01011001` | `59` | `131` |
| `Z` | 90 | `01011010` | `5A` | `132` |

### Lowercase letters

| Char | Decimal | Binary (8-bit) | Hex | Octal |
|:----:|:-------:|:--------------:|:---:|:-----:|
| `a` | 97 | `01100001` | `61` | `141` |
| `b` | 98 | `01100010` | `62` | `142` |
| `c` | 99 | `01100011` | `63` | `143` |
| `d` | 100 | `01100100` | `64` | `144` |
| `e` | 101 | `01100101` | `65` | `145` |
| `f` | 102 | `01100110` | `66` | `146` |
| `g` | 103 | `01100111` | `67` | `147` |
| `h` | 104 | `01101000` | `68` | `150` |
| `i` | 105 | `01101001` | `69` | `151` |
| `j` | 106 | `01101010` | `6A` | `152` |
| `k` | 107 | `01101011` | `6B` | `153` |
| `l` | 108 | `01101100` | `6C` | `154` |
| `m` | 109 | `01101101` | `6D` | `155` |
| `n` | 110 | `01101110` | `6E` | `156` |
| `o` | 111 | `01101111` | `6F` | `157` |
| `p` | 112 | `01110000` | `70` | `160` |
| `q` | 113 | `01110001` | `71` | `161` |
| `r` | 114 | `01110010` | `72` | `162` |
| `s` | 115 | `01110011` | `73` | `163` |
| `t` | 116 | `01110100` | `74` | `164` |
| `u` | 117 | `01110101` | `75` | `165` |
| `v` | 118 | `01110110` | `76` | `166` |
| `w` | 119 | `01110111` | `77` | `167` |
| `x` | 120 | `01111000` | `78` | `170` |
| `y` | 121 | `01111001` | `79` | `171` |
| `z` | 122 | `01111010` | `7A` | `172` |

The complete table, including punctuation and control characters, is in [`ascii-binary-cheatsheet.md`](ascii-binary-cheatsheet.md).

## Code examples

### Python

```python
def text_to_binary(text):
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))

def binary_to_text(bits):
    return bytes(int(g, 2) for g in bits.split()).decode("utf-8")

print(text_to_binary("Hello"))
# 01001000 01100101 01101100 01101100 01101111
print(binary_to_text("01001000 01101001"))
# Hi
```

### JavaScript

```javascript
const textToBinary = (text) =>
  [...new TextEncoder().encode(text)]
    .map((b) => b.toString(2).padStart(8, "0"))
    .join(" ");

const binaryToText = (bits) =>
  new TextDecoder().decode(
    Uint8Array.from(bits.trim().split(/\s+/), (g) => parseInt(g, 2))
  );
```

### Command line

```bash
python examples/binary_text.py encode "Hello"
python examples/binary_text.py decode "01001000 01101001"
```

## ASCII vs. UTF-8 (why some characters need more than 8 bits)

ASCII covers only 128 characters. **UTF-8** extends it to every written language and emoji while staying backward compatible: the first 128 code points use the same single byte as ASCII, and everything else uses 2-4 bytes. That is why `A` is one byte but an accented letter or an emoji takes several. The Python and JavaScript examples above handle this correctly by working on UTF-8 bytes.

## Other number systems at a glance

| Decimal | Binary | Octal | Hex |
|:-------:|:------:|:-----:|:---:|
| 10 | `00001010` | `012` | `0A` |
| 65 | `01000001` | `101` | `41` |
| 97 | `01100001` | `141` | `61` |
| 127 | `01111111` | `177` | `7F` |
| 255 | `11111111` | `377` | `FF` |

- Hex packs 4 bits into one digit (`0`-`F`), so one byte is always two hex digits.
- Octal packs 3 bits into one digit (`0`-`7`).

## Try it in the browser

If you would rather not convert by hand, I maintain a set of free, in-browser converters at [AllInToolz](https://allintoolz.com/):

- [Binary converter](https://allintoolz.com/binary-converter/): binary, decimal, hex and octal
- [Binary to text converter](https://allintoolz.com/binary-to-text-converter/)
- [How to convert binary to text](https://allintoolz.com/how-to-convert-binary-to-text/): a step-by-step guide

The tools run client-side. This repository is a standalone reference and does not depend on them.

## Contributing

Corrections and additions are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

Released under the [MIT License](LICENSE).
