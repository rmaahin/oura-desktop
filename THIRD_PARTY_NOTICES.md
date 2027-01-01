# Third-party notices

This project includes code ported from the projects below.

## open_oura

- Source: https://github.com/Th0rgal/open_oura at commit `ef5d6c3`
- Ported: `crates/oura-protocol/src/auth.rs` (`encrypt_nonce` and its test) to
  `src/oura_desktop/protocol/auth.py` and `tests/test_auth.py`
- Ported: `crates/oura-protocol/src/protocol.rs` (message encoding and four request builders) to
  `src/oura_desktop/protocol/commands.py`
- Ported: `crates/oura-protocol/src/protocol.rs` (message parsing), `auth.rs` (login results) and `device.rs`
  (battery), with test examples, to `src/oura_desktop/protocol/replies.py` and `tests/test_replies.py`

```text
MIT License

Copyright (c) 2026 Thomas Marchand

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
