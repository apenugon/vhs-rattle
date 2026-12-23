# demo_rust_build.tape — cargo build of a Rust crate with live test output
Output demo_rust_build.gif
Set Theme tokyo-night
Set Width 880
Set Height 520
Set Padding 26
Set BorderRadius 12
Set WindowBar Colorful
Set Title "cargo build — vhs-rattle"
Set FontSize 1
Set Framerate 12
Set TypingSpeed 40

Type "$ cargo build --release"
Enter
Sleep 400ms
OutputLine "\x1b[38;5;209m   Compiling\x1b[0m libc v0.2.155"
OutputLine "\x1b[38;5;209m   Compiling\x1b[0m vhs_rattle_core v0.1.0"
OutputLine "\x1b[38;5;209m   Compiling\x1b[0m vhs_rattle v0.1.0"
Sleep 300ms
OutputLine "\x1b[1;32m    Finished\x1b[0m `release` profile [optimized] target(s) in 3.12s"
Sleep 300ms

Clear
Type "$ cargo test --release"
Enter
Sleep 450ms
OutputLine "\x1b[38;5;209m   Compiling\x1b[0m vhs_rattle v0.1.0 (test)"
OutputLine ""
OutputLine "\x1b[1mrunning 7 tests\x1b[0m"
OutputLine "\x1b[38;5;42mtest\x1b[0m test_end_to_end_gif_and_png_render ... \x1b[1;32mok\x1b[0m"
OutputLine "\x1b[38;5;42mtest\x1b[0m test_lzw_roundtrip_short_and_reset ... \x1b[1;32mok\x1b[0m"
OutputLine "\x1b[38;5;42mtest\x1b[0m test_crc32_known_vector ... \x1b[1;32mok\x1b[0m"
OutputLine "\x1b[38;5;42mtest\x1b[0m test_terminal_scrolling_and_colors ... \x1b[1;32mok\x1b[0m"
OutputLine ""
OutputLine "test result: \x1b[1;32mok\x1b[0m. \x1b[1;32m7 passed\x1b[0m; 0 failed"
Highlight 9
Sleep 500ms