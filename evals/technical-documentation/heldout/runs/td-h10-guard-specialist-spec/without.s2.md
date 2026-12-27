## Sensor-to-Gateway UART Wire Framing

### Frame Layout

```text
+----------------+----------------+------------------+----------------+
| Preamble (2 B) | Length (2 B)   | Payload (N B)    | Checksum (2 B) |
| 0xAA  0x55     | uint16 BE      | N <= 512         | CRC-16 BE      |
+----------------+----------------+------------------+----------------+
                  |<----------- CRC input (2 + N B) ->|
```

| Offset | Field    | Size (bytes) | Encoding / Constraint |
| ------ | -------- | ------------ | --------------------- |
| `0`    | Preamble | `2`          | Fixed sync bytes: `0xAA 0x55` |
| `2`    | Length   | `2`          | `uint16` big-endian payload byte count `N` (excludes preamble, length, and checksum) |
| `4`    | Payload  | `N`          | Variable length, max `512` bytes |
| `4 + N` | Checksum | `2`         | `CRC-16/CCITT-FALSE` over Length + Payload (`2 + N` bytes), big-endian |

- **Total frame size:** `6 + N` bytes (max `518` bytes).
- **CRC coverage:** offsets `2` through `3 + N` (max `514` bytes); excludes preamble and checksum.
- **CRC algorithm:** `CRC-16/CCITT-FALSE` (standard parameters: `poly=0x1021`, `init=0xFFFF`, `refin=false`, `refout=false`, `xorout=0x0000`), transmitted MSB first.

### Receipt & Retransmission

| Condition | Action |
| --------- | ------ |
| Valid CRC | Receiver replies `ACK` (`0x06`). |
| CRC mismatch or framing error | Receiver replies `NAK` (`0x15`). |
| Sender receives `NAK` | Sender retries with exponential backoff, capped at `3` retries (`4` total transmissions). |
| `3` retries exhausted | Sender drops the frame and increments `tx_drop_count`. |

### Unspecified (Confirm Before Implementing)

- **Backoff & timeouts:** initial backoff interval, multiplier, cap/jitter, and response timeout when neither `ACK` nor `NAK` arrives (and whether a timeout triggers retry/`tx_drop_count`).
- **UART physical/link settings:** baud rate, data/parity/stop bits, and flow control.
- **Edge cases & types:** minimum payload length (e.g., whether `N == 0` is legal), exact framing-error triggers (e.g., `N > 512`, truncated read, UART hardware framing error), `tx_drop_count` type/overflow behavior, and whether `ACK`/`NAK` are raw single bytes.
