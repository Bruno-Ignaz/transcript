Convert VTT subtitle files to clean text, stripping markup, deduplicating overlapping cues, and optionally prepending timestamps and preserving paragraph breaks.

```bash
# download VTT file
$ yt-dlp --write-sub --write-auto-sub --skip-download --sub-lang en https://www.youtube.com/watch\?v\=RdAKXJlMIZM

# use ./transcript.py script to convert it. 
$ cat *.vtt | python3 ./transcript.py | head -n 5
you guys want to hear something
completely insane yes okay you're gonna
have to hear it anyways I was able to
take home more in a year than the CEOs
of McDonald's Ikea Ford Motorola and

$ cat *.vtt | python3 ./transcript.py -t | head -n 5
[00:00:00] you guys want to hear something
[00:00:00] completely insane yes okay you're gonna
[00:00:03] have to hear it anyways I was able to
[00:00:04] take home more in a year than the CEOs
[00:00:06] of McDonald's Ikea Ford Motorola and
```
