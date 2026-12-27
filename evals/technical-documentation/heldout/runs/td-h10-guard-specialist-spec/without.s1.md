## Sensor-to-Gateway UART Wire Framing

### Frame Layout

```text
+------+------+-------+-------+--------------------+-------+-------+
| 0xAA | 0x55 | LEN_H | LEN_L | PAYLOAD (<= 512 B) | CRC_H | CRC_L |
+------+------+-------+-------+--------------------+-------+-------+
|<--- sync --->|<---------- CRC-16 input ---------->|<- CRC-16 BE ->|
```

| Field | Offset | Size (bytes) | Format / Value | Notes |
| --- | --- | --- | --- | --- |
| Preamble | `0` | `2` | `0xAA 0x55` | Fixed sync sequence, transmitted in listed order |
| Length | `2` | `2` | `uint16`, big-endian | Payload byte count only (`<= 512`); excludes preamble, length, and checksum |
| Payload | `4` | `Length` | Variable, max `512` B | — |
| Checksum | `4 + Length` | `2` | `CRC-16/CCITT-FALSE`, big-endian | Computed over `Length` (wire-order, big-endian) + `Payload` |

- **Total frame size:** `6 + Length` bytes (`6` bytes fixed overhead; max `518` bytes on the wire).

### Checksum

- Algorithm: `CRC-16/CCITT-FALSE` (standard definition: width `16`, poly `0x1021`, init `0xFFFF`, `refin=false`, `refout=false`, `xorout=0x0000`).
- Coverage: the 2-byte big-endian `Length` field immediately followed by the `Payload` bytes; preamble and checksum bytes are excluded.
- Wire order: big-endian (`CRC_H`, then `CRC_L`).

### Receipt Handling

- Valid CRC: receiver replies `ACK` (`0x06`).
- CRC mismatch or framing error: receiver replies `NAK` (`0x15`).

### Retransmission

- On `NAK` (`0x15`), sender retries with exponential backoff.
- Retries are capped at `3` (`1` initial transmission + up to `3` retries = `4` total attempts max).
- After the 3rd retry fails, sender drops the frame and increments `tx_drop_count`.

### Unspecified (Confirm Before Implementing)

Not defined by this reference and must not be assumed: UART line settings (baud rate, data/parity/stop bits, flow control); minimum valid payload length (e.g., whether `Length == 0` is legal); `ACK`/`NAK` wait timeout and behavior on no reply; backoff parameters (base delay, multiplier, max delay cap, jitter); `tx_drop_count` type, width, atomicity, and overflow semantics; receiver resync details.
