# `vhs-rattle`

**A zero-Chromium, zero-ffmpeg, formally verified `.tape` terminal demo compositor + native MCP server in one `309 KB` static binary.**

`vhs-rattle` reads declarative [Charm VHS](https://github.com/charmbracelet/vhs)-style `.tape` scripts and renders studio-grade animated **GIF89a** demos, crisp **PNG** keyframes, and **SVG** outputs — with an embedded 8×16 bitmap font, macOS window chrome + soft drop shadows, 4 built-in themes (`dracula`, `tokyo-night`, `github-light`, `nord`), ANSI 16/256-color SGR highlighting, and a real O(1) hash-table LZW GIF encoder — written 100% in **Rattle** with an **AnTT-proved** core (`vhs_rattle_core`).

No headless browser. No `ttyd`. No `ffmpeg`. No dynamic libraries (`ldd`: `statically linked`).

[![Built with maraca](https://img.shields.io/badge/built%20with-maraca-f5b82e)](https://github.com/apenugon/maraca)
[![maraca.dev vhs_rattle](https://img.shields.io/badge/maraca.dev-vhs__rattle-10b981)](https://maraca.dev/#/seeds/vhs_rattle)

---

## Visual Showcase (rendered directly by `vhs_rattle`)

| `demo_maraca.tape` (Dracula) | `demo_htop.tape` (Nord) |
|---|---|
| ![maraca demo](docs/img/demo_maraca.png) | ![htop demo](docs/img/demo_htop.png) |

| `demo_rust_build.tape` (Tokyo Night) | `demo_git_diff.tape` (GitHub Light) |
|---|---|
| ![rust build demo](docs/img/demo_rust_build.png) | ![git diff demo](docs/img/demo_git_diff.png) |

Animated GIF outputs live alongside the keyframes in [`docs/img/`](docs/img/) (`demo_maraca.gif`, `demo_htop.gif`, `demo_rust_build.gif`, `demo_git_diff.gif`).

---

## Real Measured Performance

Measured on Linux x86-64 (cold-start CLI wall-clock time, 3 runs each, 900×540 canvas):

| Workload | `vhs-rattle` (`263 KB` static ELF) | Typical Charm `vhs` (Chromium + ttyd + ffmpeg) | Output Size |
|---|---:|---:|---:|
| `demo_htop.tape` → full multi-frame GIF | **321 ms** (min 315 ms) | ~15,000–30,000 ms | 235 KB |
| `demo_maraca.tape` → full multi-frame GIF | **446 ms** (min 439 ms) | ~15,000–45,000 ms | 301 KB |
| `demo_maraca.tape` → 900×540 PNG keyframe | **393 ms** (min 392 ms) | ~10,000–20,000 ms | 1.9 MB |
| `demo_rust_build.tape` → full multi-frame GIF | **488 ms** | ~15,000–45,000 ms | 258 KB |
| `demo_git_diff.tape` → full multi-frame GIF | **473 ms** | ~15,000–35,000 ms | 335 KB |

*Note: Charm `vhs` drives a real PTY + headless Chromium + `ffmpeg` to capture live shell execution, whereas `vhs-rattle` is a deterministic, browser-free `.tape` compositor for CI, docs, and AI agents that want reproducible terminal demos in under half a second.*

---

## Quick Start

### Download the static binary (`309 KB`, zero dependencies)

Download `vhs-rattle-x86_64-linux` from the [GitHub Releases](https://github.com/apenugon/vhs-rattle/releases) page, or build from source with [`maraca`](https://maraca.dev):

```bash
maraca build --locked
./target/maraca/vhs_rattle examples/demo_maraca.tape -o demo.gif --keyframe demo.png
```

### Use as a Native MCP Server (`--mcp`, zero Chromium / Node / Python)

`vhs-rattle --mcp` speaks newline-delimited JSON-RPC 2.0 over stdio (MCP `2024-11-05` / `2025-03-26`) and exposes `render_tape` (`.gif`, `.png`, `.svg` + optional keyframe PNG) and `validate_tape`:

```json
{
  "mcpServers": {
    "vhs-rattle": {
      "command": "/path/to/vhs-rattle-x86_64-linux",
      "args": ["--mcp"]
    }
  }
}
```

### Install the verified core library (`vhs_rattle_core`)

```bash
maraca add vhs_rattle_core
# or with upstream cargo-rattle (built-in maraca index):
cargo rattle add vhs_rattle_core --index maraca
# or with cargo-rattle:
cargo-rattle add vhs_rattle_core --index https://maraca.dev/rattle-index/
```

### Supported `.tape` directives

```tape
Output demo.gif
Set Theme dracula          # dracula | tokyo-night | github-light | nord
Set Width 900
Set Height 540
Set Padding 28
Set BorderRadius 14
Set WindowBar Colorful     # Colorful | Rings | None
Set Title "maraca - verify a Rattle project"
Set FontSize 1             # 1 | 2
Set Framerate 12
Set TypingSpeed 45

Type "$ maraca shake --brief"
Enter
Sleep 300ms
OutputLine "\x1b[1;32m[OK]\x1b[0m proof tier   : \x1b[1;32mFULL SPEC (12/12)\x1b[0m"
Highlight 6
```

---

## Formal Verification Summary

See [`PROOFS.md`](PROOFS.md) for the exact proved-vs-tested boundary:

- **`crates/vhs_rattle_core` (`★ FULL SPEC`, `12/12` public functions):** 100% functionally proved in AnTT (`0` axioms, `0` holes), `12/12` Couplet `ONE-LINER` uniqueness verified, and `12/12` mutation kills (`100.0%`). Covers VT cursor clamping, ANSI SGR parameter clamping, framebuffer pixel-offset bounds, alpha-blend channel closure `[0, 255]`, GIF canvas/delay/palette/LZW code bounds, window chrome bounds, and zoom clamping.
- **Root binary (`vhs_rattle`, `src/*.rt`):** Compiled whole-program verified with `require_proved = true`, `0` axioms, `0` holes, `15/15` unit/integration tests passing — proving memory, slice-bounds, arithmetic-overflow, and cast safety across the parser, terminal emulator, SDF renderer, PNG encoder, GIF89a LZW encoder, SVG emitter, and JSON-RPC 2.0 MCP server.

---

## License

Apache-2.0 — see [`LICENSE`](LICENSE).
