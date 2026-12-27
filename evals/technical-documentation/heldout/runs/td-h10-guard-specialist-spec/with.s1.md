## Sensor-to-Gateway UART Wire Framing Reference

### Frame Layout

```text
+-------------+-------------+------------------+-------------+
|  Preamble   |   Length    |     Payload      |  Checksum   |
|  0xAA 0x55  |  uint16 BE  |  N B (max 512)   |  uint16 BE  |
+-------------+-------------+------------------+-------------+
     2 B           2 B              N B              2 B
              |<------- CRC-16/CCITT-FALSE ------->|
```

Total frame size: `6 + N` bytes (max `518` bytes).

| Offset (B) | Field | Size (B) | Type | Endianness | Description |
| ---: | --- | ---: | --- | --- | --- |
| `0` | Preamble | `2` | `uint8[2]` | — | Sync bytes, transmitted `0xAA` then `0x55`. |
| `2` | Length | `2` | `uint16` | Big-endian | Payload byte count `N` (max `512`). Excludes preamble, length, and checksum. |
| `4` | Payload | `N` | `uint8[N]` | — | Variable-length payload, max `512` bytes. Min length: `[TBD]`. |
| `4 + N` | Checksum | `2` | `uint16` | Big-endian | `CRC-16/CCITT-FALSE` computed over Length + Payload (`2 + N` bytes, offsets `2` through `4 + N - 1`). |

### Receipt Handling

| Response | Byte | Direction | Condition |
| --- | --- | --- | --- |
| `ACK` | `0x06` | Receiver → Sender | Valid CRC |
| `NAK` | `0x15` | Receiver → Sender | CRC mismatch or framing error |

### Retransmission Rules

- On `NAK` (`0x15`), the sender retries the frame with exponential backoff (`[TBD: initial delay, multiplier, cap, jitter]`).
- Retries are capped at `3` (1 initial transmission + up to `3` retries).
- After the 3rd retry fails, the sender drops the frame and increments `tx_drop_count` (`[TBD: type and overflow behavior]`).
- Missing response (neither `ACK` nor `NAK` received): `[TBD: timeout duration and handling]`.

### Open Items to Confirm Before Publishing

- UART physical/line settings (baud rate, data bits, parity, stop bits, flow control).
- Minimum valid payload length (whether `N = 0` is permitted) and receiver behavior when `Length > 512`.
- Exact conditions classified as a framing error for `NAK` (e.g., UART peripheral framing error vs. length out of range vs. sync loss), and whether `ACK`/`NAK` are transmitted as unframed single bytes.
- Response timeout interval and whether a timeout consumes a retry or drops the frame.
- Exponential backoff parameters (initial delay, multiplier, maximum delay, jitter) and whether backoff resets after `ACK`.
- `tx_drop_count` C type, width, and overflow semantics (wrap vs. saturate).
- Canonical `CRC-16/CCITT-FALSE` parameter list and a known-good test vector if firmware wants the spec self-contained.
- Whether the link is strictly sensor → gateway or uses the same framing in the reverse direction.
