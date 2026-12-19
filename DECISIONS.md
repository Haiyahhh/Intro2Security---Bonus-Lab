2026-12-19 | Uy | Certificate dict dùng 2 field `"username"` và `"public_key"` (bytes, dạng DER); cặp khóa định danh lưu ở `self._identity` | Task A / `uy/certificates`
2026-12-19 | Uy | `self.conns[name]` dùng các key `"DHs"`, `"DHr"`, `"rk"`, `"CKs"`, `"CKr"`; receiver ban đầu dùng `self._identity` làm `"DHs"` và `"DHr": None` | Signal spec 3.3 / `uy/session`
2026-12-19 | Uy | `hkdf(dh_out, rk, "ratchet")` -- `rk` làm salt, `info_str = "ratchet"` (cần khớp với `kdf_rk` của Hoài Anh) | Signal spec 5.2 / `uy/session`

