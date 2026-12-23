# demo_git_diff.tape — inspecting a commit diff with git
Output demo_git_diff.gif
Set Theme github-light
Set Width 860
Set Height 500
Set Padding 24
Set BorderRadius 12
Set WindowBar Colorful
Set Title "git show — fix bounds check"
Set FontSize 1
Set Framerate 12
Set TypingSpeed 40

Type "$ git show --stat HEAD"
Enter
Sleep 400ms
OutputLine "\x1b[1;33mcommit\x1b[0m 9f3a1c2 (HEAD -> main, origin/main)"
OutputLine "Author: apenugon <apenugon@users.noreply.github.com>"
OutputLine "Date:   Wed Dec 23 18:02:11 2026 +0000"
OutputLine ""
OutputLine "    render: guard framebuffer index before write"
OutputLine ""
OutputLine " src/render.rt | \x1b[1;32m6 ++++++\x1b[0m\x1b[1;31m1-\x1b[0m"
OutputLine " 1 file changed, 6 insertions(+), 1 deletion(-)"
Sleep 400ms

Clear
Type "$ git diff HEAD~1 -- src/render.rt"
Enter
Sleep 350ms
OutputLine "\x1b[1;36mdiff --git a/src/render.rt b/src/render.rt\x1b[0m"
OutputLine "\x1b[1;36m@@ -41,7 +41,12 @@ pub fn fb_set(fb: &mut Fb, x: usize, ...) {\x1b[0m"
OutputLine "     if !fb_pixel_offset_safe(x as u32, y as u32, ...) {"
OutputLine "         return;"
OutputLine "     }"
OutputLine "\x1b[1;32m+    let i = (y.saturating_mul(fb.width) + x).saturating_mul(4);\x1b[0m"
OutputLine "\x1b[1;31m-    let i = (y * fb.width + x) * 4;\x1b[0m"
OutputLine "     fb.data[i] = r;"
Highlight 6
Sleep 500ms