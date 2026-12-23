# demo_htop.tape — live system monitor dashboard
Output demo_htop.gif
Set Theme nord
Set Width 900
Set Height 540
Set Padding 28
Set BorderRadius 14
Set WindowBar Colorful
Set Title "htop - system monitor"
Set FontSize 1
Set Framerate 10
Set TypingSpeed 30

Type "$ htop"
Enter
Sleep 250ms
OutputLine "\x1b[1;37m  Tasks:\x1b[0m \x1b[1;32m214\x1b[0m, \x1b[1;31m3\x1b[0m running   \x1b[1mLoad average:\x1b[0m 0.42 0.31 0.28"
OutputLine "\x1b[1m  CPU[\x1b[0m\x1b[1;32m||||||||\x1b[0m\x1b[38;5;244m........\x1b[0m\x1b[1;37m 33.1%]\x1b[0m  \x1b[1mMem[\x1b[0m\x1b[1;33m||||||||||\x1b[0m\x1b[38;5;244m......\x1b[0m\x1b[1;37m 62.4%]\x1b[0m"
OutputLine "\x1b[1m  Swp[\x1b[0m\x1b[1;36m|\x1b[0m\x1b[38;5;244m...............\x1b[0m\x1b[1;37m  1.2%]\x1b[0m  \x1b[1mUptime:\x1b[0m 14 days, 06:22:18"
OutputLine ""
OutputLine "\x1b[1;36m  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM   TIME+\x1b[0m"
OutputLine "  4821 akul      20   0   1.2g  142m   88m S  24.3   4.1   0:12.44"
OutputLine "  4822 akul      20   0   1.2g  140m   88m S  18.7   4.0   0:09.31"
OutputLine "  1042 root      20   0  982m   54m   32m S   6.1   1.5   3:44.02"
OutputLine "  2210 akul      20   0  512m   38m   24m S   3.4   1.1   1:02.18"
OutputLine "  3391 postgres  20   0  742m   61m   48m S   2.2   1.7  12:03.55"
Sleep 300ms

OutputLine ""
OutputLine "\x1b[1;32m  vhs-rattle\x1b[0m rendered 18 frames in \x1b[1;36m0.95s\x1b[0m (0 Chromium, 0 ffmpeg)"
Highlight 2
Sleep 400ms
