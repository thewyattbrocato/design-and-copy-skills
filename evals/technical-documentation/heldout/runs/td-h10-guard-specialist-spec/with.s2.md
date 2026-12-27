## Sensor-to-Gateway UART Wire Framing

All multi-byte fields are transmitted big-endian (MSB first). `L` denotes the decoded `Length` field value (total frame size: `6 + L` bytes; max `518` bytes).

```text
+------------+-------------+------------------+-------------+
| Preamble   | Length (L)  | Payload          | CRC-16      |
| 0xAA 0x55  | uint16 BE   | L bytes (<= 512) | 16-bit BE   |
| 2 B        | 2 B         | L B              | 2 B         |
+------------+-------------+------------------+-------------+
             |<-- CRC-16/CCITT-FALSE scope -->|
```

### Frame Layout

| Offset (bytes) | Size (bytes) | Field | Type / Endianness | Description |
| --- | --- | --- | --- | --- |
| `0` | `2` | Sync preamble | Literal bytes | Fixed `0xAA 0x55` (`0xAA` transmitted first). |
| `2` | `2` | Length (`L`) | `uint16`, big-endian | Payload byte count only; excludes preamble, length, and checksum. |
| `4` | `L` (max `512`) | Payload | Variable-length bytes | Frame payload (`[TBD: confirm minimum L, 0 vs. 1]`). |
| `4 + L` | `2` | Checksum | `CRC-16/CCITT-FALSE`, big-endian | Computed over `Length` + `Payload` (offsets `2` through `3 + L`, inclusive; `2 + L` bytes). Excludes preamble and checksum. |

### Receipt Handling

| Signal | Byte | Condition |
| --- | --- | --- |
| `ACK` | `0x06` | Valid CRC. |
| `NAK` | `0x15` | CRC mismatch or framing error. |

### Retransmission

- On `NAK`, sender retransmits the frame with exponential backoff (`[TBD: initial delay, multiplier, max cap, jitter]`).
- Retries are capped at `3` (max `4` total transmissions per frame).
- After the 3rd failed retry, sender drops the frame and increments `tx_drop_count`.

### Open items to confirm before publishing

- [ ] UART line configuration (baud rate, data bits, parity, stop bits, flow control).
- [ ] Minimum valid payload length (`L == 0` allowed or rejected as framing error) and parser resync behavior on `L > 512` or framing error.
- [ ] Exponential backoff parameters (initial delay, multiplier, ceiling, and any jitter).
- [ ] `ACK`/`NAK` wire format (raw single byte vs. framed), response/inter-byte timeouts, and whether a timeout follows the same retry and `tx_drop_count` path as `NAK`.
- [ ] `tx_drop_count` C type/width and overflow semantics (saturating vs. wrapping).
