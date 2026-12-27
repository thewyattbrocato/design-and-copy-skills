## Sensor-to-Gateway UART Wire Framing

### Frame Layout

```text
+---------------+-------------------+------------------------+------------------+
| Sync Preamble | Length (N)        | Payload                | Checksum         |
| 0xAA 0x55 (2B)| uint16 BE (2B)    | N bytes (max 512 B)    | CRC-16 BE (2B)   |
+---------------+-------------------+------------------------+------------------+
                |<--------- CRC-16/CCITT-FALSE input -------->|
```

| Byte Offset | Field | Size (bytes) | Format / Constraint | Included in CRC |
| --- | --- | --- | --- | --- |
| `0..1` | Sync preamble | 2 | Fixed byte sequence `0xAA`, `0x55` | No |
| `2..3` | Length (`N`) | 2 | `uint16`, big-endian; payload byte count only (excludes preamble, length, and checksum) | Yes |
| `4..(3 + N)` | Payload | `N` | Variable length, max `512` bytes | Yes |
| `(4 + N)..(5 + N)` | Checksum | 2 | `CRC-16/CCITT-FALSE`, big-endian | No |

- **Total frame size:** `6 + N` bytes (max `518` bytes).

### Checksum

- **Algorithm:** `CRC-16/CCITT-FALSE` (16-bit, polynomial `0x1021`, initial value `0xFFFF`, unreflected input/output, final XOR `0x0000`).
- **Coverage:** Contiguous `length` + `payload` bytes (`2 + N` bytes, offsets `2..(3 + N)`).
- **Wire order:** Big-endian (MSB first).

### Receipt Handling & Retransmission

- **Receiver responses:**
  - `ACK` (`0x06`) — valid CRC.
  - `NAK` (`0x15`) — CRC mismatch or framing error.
- **Sender retry policy:**
  - On `NAK`, retransmit the frame using exponential backoff.
  - Cap at **3 retries** (4 total transmissions: initial send + up to 3 retries).
  - If the 3rd retry fails, drop the frame and increment `tx_drop_count`.

### Unspecified (Confirm Before Implementation)

The verified specification above does not define:
- UART physical/line settings (baud rate, data/parity/stop bits, flow control).
- Exponential backoff timing parameters (initial delay, multiplier, max delay, jitter).
- Response timeout and behavior when neither `ACK` nor `NAK` is received.
- Minimum payload length (whether `N == 0` is valid or a framing error).
- Exhaustive framing-error conditions and receiver resynchronization rules (e.g., `0xAA 0x55` appearing inside payload or error recovery).
