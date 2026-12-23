# Proof Scope & Verification Boundaries (`vhs-rattle`)

This document states precisely **what is formally proved in AnTT**, **what is tested**, and **what is not proved** in `vhs-rattle` v0.1.0.

---

## 1. Formally Proved Functional Core (`crates/vhs_rattle_core`)

Verified with `maraca shake`, `maraca audit --level full_spec`, `maraca audit --mutate --max-mutants 12`, and `rattle-couplet` (`v0.6.0`):

| Metric | Result |
|---|---|
| Proof tier | `★ FULL SPEC` (`12/12` public functions) |
| Axioms / proof holes / `unsafe` | `0` / `0` / `0` |
| Couplet uniqueness check | `12/12 ONE-LINER` · `0` loose · `0` impossible |
| Mutation kill rate | `12/12` killed (`100.0%`, `0` survivors) |

The 12 functionally specified and proved guards in [`crates/vhs_rattle_core/src/lib.rt`](crates/vhs_rattle_core/src/lib.rt) (with specs in [`specs/Lib.antt`](crates/vhs_rattle_core/specs/Lib.antt) and standalone universally quantified theorems in [`proofs/Lib.antt`](crates/vhs_rattle_core/proofs/Lib.antt)) prove exact mathematical semantics for:

1. VT terminal cursor column and row clamping (`vt_cursor_col_clamp`, `vt_cursor_row_clamp`)
2. ANSI SGR parameter clamping and terminal dimension validation
3. Framebuffer pixel-offset overflow/bounds safety (`fb_pixel_offset_safe`)
4. Alpha-blending channel closure into `[0, 255]` (`alpha_blend_channel`)
5. GIF89a canvas bounds, centisecond frame delay clamping, palette index bounds, and 12-bit LZW code safety
6. Window chrome geometry bounds and zoom factor clamping

---

## 2. Whole-Program Safety Proof (`src/*.rt` — Root Binary)

The root CLI executable (`vhs_rattle`, `263 KB` static x86-64 ELF) compiles with `require_proved = true`, `0` axioms, `0` proof holes, and `0` `unsafe` blocks. Rattle's compiler + AnTT prove:

- **Memory and bounds safety:** Every framebuffer write, terminal cell access, font glyph lookup, palette lookup, hash-table probe, and PNG/GIF/SVG buffer index is statically proved in-bounds.
- **Arithmetic & cast safety:** Every integer addition, subtraction, multiplication, shift, division, and narrowing cast (`usize → u32`, `u64 → i32`, `u32 → u8`) is proved free of overflow/underflow/divide-by-zero across all reachable inputs.

---

## 3. What Is Tested (Not Formally Proved)

The following end-to-end properties are validated by the 14 automated tests (`maraca shake`) and visual inspection of the rendered outputs in `docs/img/`, **not** by functional AnTT theorems:

- Full `.tape` grammar compatibility with every upstream Charm VHS directive
- Visual typography aesthetics, color harmony, drop-shadow softness, and human readability of rendered PNGs/GIFs
- Bit-level compliance of the GIF89a LZW stream and PNG zlib/CRC/Adler-32 framing against third-party decoders (validated by unit vectors including `CRC-32("123456789") = 0xCBF43926`, `Adler-32("Wikipedia") = 0x11E60398`, and decoding all 4 rendered PNGs/GIFs)
- OS filesystem I/O (`fs::read`, `fs::write`) and CLI argument handling (`#[unconfined]` I/O boundary)

All proofs hold under [Rattle's documented threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md).
