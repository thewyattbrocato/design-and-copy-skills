## Sensor-to-Gateway UART Wire Framing

### Frame Layout

```text
[ 0xAA | 0x55 ][ Length (2 B, BE) ][ Payload (N B, max 512) ][ CRC-16 (2 B, BE) ]
               |<-------- CRC-16/CCITT-FALSE scope -------->|
```

| Offset (bytes) | Size (bytes) | Field | Type / Format | Byte Order | Description |
| --- | --- | --- | --- | --- | --- |
| `0` | `2` | Sync preamble | Fixed bytes | Wire order: `0xAA`, `0x55` | Frame start marker (`0xAA 0x55`). |
| `2` | `2` | Length | `uint16` | Big-endian | Payload byte count (`N`). Excludes preamble, length, and checksum. |
| `4` | `N` | Payload | Variable bytes | — | Max `512` bytes (`N <= 512`). Min length: `[TBD: 0 vs. 1 byte]`. |
| `4 + N` | `2` | Checksum | `CRC-16/CCITT-FALSE` | Big-endian | Computed over `2 + N` bytes starting at offset `2` (length + payload). |

- Total frame size: `6 + N` bytes (max `518` bytes).

### Receipt Handling

| Condition | Receiver Reply | Byte Value |
| --- | --- | --- |
| Valid CRC | `ACK` | `0x06` |
| CRC mismatch | `NAK` | `0x15` |
| Framing error | `NAK` | `0x15` |

### Retransmission

- On `NAK` (`0x15`), the sender retries the frame with exponential backoff (`[TBD: initial delay, multiplier, max delay, and jitter]`).
- Retries are capped at `3` (`4` total transmissions, including the initial attempt).
- After the third failed retry, the sender drops the frame and increments `tx_drop_count`.

### Open Items for Engineering Confirmation

- UART parameters: baud rate, data bits, parity, stop bits, and flow control.
- Minimum payload length (`0` allowed vs. `>= 1`) and handling for `Length > 512` (e.g., framing error with `NAK`).
- Exact framing-error triggers and resync behavior when `0xAA 0x55` appears inside payload bytes (and whether byte-stuffing is absent).
- Reply framing (`ACK`/`NAK` as bare single bytes vs. wrapped), reply timeout duration, and sender action on timeout (no reply).
- Exponential backoff schedule (base interval, multiplier, cap, jitter).
- Duplicate-frame handling on lost `ACK`.
- `tx_drop_count` type, width, wrap vs. saturation behavior, and reset semantics.
