# demo_maraca.tape — vhs-rattle self-demo: build & verify a Rattle project
Output demo_maraca.gif
Set Theme dracula
Set Width 900
Set Height 540
Set Padding 28
Set BorderRadius 14
Set WindowBar Colorful
Set Title "maraca - verify a Rattle project"
Set FontSize 1
Set Framerate 12
Set TypingSpeed 45

Type "$ maraca shake --brief"
Enter
Sleep 300ms
OutputLine "\x1b[1;32m[OK]\x1b[0m proof tier   : \x1b[1;32mFULL SPEC (12/12)\x1b[0m"
OutputLine "\x1b[1;32m[OK]\x1b[0m couplet      : \x1b[1;32m12/12 ONE-LINER\x1b[0m"
OutputLine "\x1b[1;32m[OK]\x1b[0m axioms/holes : 0 / 0"
Sleep 250ms

Type "$ maraca audit --mutate --max-mutants 12"
Enter
Sleep 300ms
OutputLine "killing 12 mutants in crates/vhs_rattle_core ..."
OutputLine "\x1b[1;32m12/12\x1b[0m mutants killed  \x1b[38;5;244m(100.0%, 0 survivors)\x1b[0m"
Sleep 250ms

Type "$ maraca build"
Enter
Sleep 300ms
OutputLine "\x1b[38;5;81mCompiling\x1b[0m vhs_rattle_core v0.1.0"
OutputLine "\x1b[38;5;81mCompiling\x1b[0m vhs_rattle v0.1.0"
OutputLine "\x1b[1;32mFinished\x1b[0m verified static ELF in 0.41s"
OutputLine "\x1b[38;5;244m  target/maraca/vhs_rattle (251 KB, 0 deps)\x1b[0m"
Highlight 6
Sleep 400ms
