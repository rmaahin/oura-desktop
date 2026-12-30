# Ring hex codes

Reference for the bytes exchanged with the ring. This is not a list of what we may send: only the allowlist in
`src/oura_desktop/protocol/allowlist.py` decides that.

**Evidence:** everything here was read in [open_oura](https://github.com/Th0rgal/open_oura) at `ef5d6c3`, mainly
`docs/horizon-ring3-protocol-cheatsheet.md` (Gen 3, firmware 3.4.3) and `crates/oura-protocol/src/`.
**Nothing here has been tested on our ring (firmware 3.4.0).**

## Message shape

`type, length, contents`. The type and length are one byte each. Numbers longer than one byte are little-endian,
meaning the lowest byte comes first.

Type `2f` is shared by many commands, so the first byte of its contents says which one it is. For example, `2f 01 2b`
is type `2f`, 1 byte of contents, command `2b`.

A reply's type, or its `2f` command byte, is normally the request's plus one: `0c` is answered by `0d`, `2b` by `2c`.

## Commands we build

These are in `src/oura_desktop/protocol/commands.py`. The parts column splits the hex code into type, length and
contents.

| Purpose | Full hex code | Parts | Function |
|---|---|---|---|
| Battery level | `0c00` | `0c 00` | `battery_request()` |
| Ask for a nonce | `2f012b` | `2f 01 2b` | `auth_nonce_request()` |
| Log in | `2f112da38a8772d3acb6db5c2b516dd56987c8` | `2f 11 2d` + 16-byte answer | `authenticate_request(answer)` |
| Install a key (**ask first**) | `24104431967d8bacc2659743142b68391d9a` | `24 10` + 16-byte key | `set_auth_key_request(key)` |

The answer and key shown are open_oura's published example, not ours. Never put a real key in this file, and never
print or log the "install a key" message, because it contains the key.

Their replies:

| Reply to | Full hex code | Parts |
|---|---|---|
| Battery level | Varies | `0d 06` + 6 bytes; the first is the percentage, so `5a` means 90% |
| Ask for a nonce | `2f102c0e2d6a0a08c99b4365f458e6e97382` | `2f 10 2c` + 15-byte nonce (published example) |
| Log in | `2f022e00` | `2f 02 2e` + result, see below |
| Install a key | `250100` | `25 01` + `00` when installed |

## Login results

| Full hex code | Result byte | Meaning |
|---|---|---|
| `2f022e00` | `00` | Success |
| `2f022e01` | `01` | Wrong answer, so probably the wrong key |
| `2f022e02` | `02` | Factory-reset: no key is installed |
| `2f022e03` | `03` | Not the device the ring was originally set up with |

If a command that needs a login is sent before logging in, the ring replies `2f022f01`.

## Commands we may need later

We have no code for these yet. Where a command has changeable parts, the hex code is an example.

| Purpose | Full hex code | Parts | Reply type | Rule |
|---|---|---|---|---|
| Firmware and Bluetooth address | `0803000000` | `08 03` + `00 00 00` | `09` | Read-only. The reply contains the address, so never commit it. |
| Serial number | `1803080010` | `18 03` + `08 00 10` | `19` | Read-only. Never commit the reply. |
| Fetch stored records | `10090000000008ffffffff` (from the start, up to 8, all types) | `10 09` + start time (4 bytes), maximum count (1), filter (4) | Records, then an `11` summary | Read-only |
| Set the ring's clock | `120900f153650000000002` (1700000000 seconds, UTC+1) | `12 09` + UTC seconds (8 bytes), time zone in half hours (1) | `13` | **Ask first** |
| Read a measurement's status | `2f022004` (blood oxygen) | `2f 02 20` + measurement | `2f`, command `21` | Read-only |
| Turn a measurement on or off | `2f03220401` (blood oxygen, automatic) | `2f 03 22` + measurement, mode | `2f`, command `23` | **Ask first** |

| Measurement | Code | Read its status |
|---|---|---|
| Daytime heart rate | `02` | `2f022002` |
| Exercise heart rate | `03` | `2f022003` |
| Blood oxygen | `04` | `2f022004` |
| Resting heart rate | `08` | `2f022008` |
| Real steps | `0b` | `2f02200b` |

Modes: `00` off, `01` automatic, `02` requested, `03` live.

## Commands to avoid

| Command | Full hex code | Rule |
|---|---|---|
| Unclear | `160102` | Don't send without asking. Projects disagree about whether it's normal or dangerous. |
| Factory reset | Type `1a`; full code left out on purpose | Never add to the code. It erases the key, the pairings and the stored records. |
| Firmware updates | Left out on purpose | Never add to the code. The ring stays on 3.4.0. |

## Record types

Message types from `41` upwards are stored records sent by the ring, not commands.

| Type | Contains |
|---|---|
| `41` | Ring started up |
| `42`, `85` | Clock information, used to date records |
| `45`, `53` | Ring state and wear state |
| `46`, `69`, `75` | Skin temperature |
| `47`, `6b`, `72` | Motion |
| `50` | Activity level (MET) |
| `5a` | Sleep stages |
| `5d` | Heart rate and HRV, in 5-minute steps |
| `60`, `80` | Heartbeat intervals |
| `6a` | Sleep heart rate and breathing |
| `6f` | Blood oxygen |
| `76` | Bedtime start and end |

Not every ring sends all of these. Gen 3 firmware versions differ, especially for `5a` and `6a`.

## Bluetooth IDs

These are the same for every Oura ring, so they don't identify ours.

| ID | Used for |
|---|---|
| `98ed0001-a541-11e4-b6a0-0002a5d5c51b` | The Oura service, used to recognise a ring |
| `98ed0002-a541-11e4-b6a0-0002a5d5c51b` | Writing commands |
| `98ed0003-a541-11e4-b6a0-0002a5d5c51b` | Receiving replies and records |
