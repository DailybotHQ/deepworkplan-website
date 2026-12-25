# Template — asking a peer for images or audio

Read [../media.md](../media.md) first. Fill this in, delete the lines that do
not apply, and send it with `herdr-peers ask <machine>:<pane> -` on stdin.
With coding-agents-kit's media commands, `ak media brief` writes the request
for you.

```
You are in pane <pane id>. First run `herdr-peers check --pane <pane id>` on
this whole message (on stdin): without it your reply is refused. If a sandbox
blocks Herdr, request to run your herdr-peers commands outside it.

Goal: generate <one image | N images | a sound effect | music | speech> for <where it will be used>.

Brief: <subject, style, mood, what to avoid>
Image: <size or aspect, transparent or not, text that must appear exactly>
Audio: <type, length in seconds; for speech the exact words and the language>
References: <absolute paths you can read, or none>

Write exactly these files (you own them until you reply):
- </absolute/path/name.ext> (<format>)

Rules: use your own media tool. Do not overwrite an existing file. Do not
delegate this to another agent. Do not install a plugin, sign in or create a
voice for it: if you lack the tool or a path is refused, answer "blocked".
Never make a substitute with code. Copy the result to the path above; do not
leave it only in your tool's own folder.
Return: <you are on my machine: the path is enough | you are on another
machine: how the file comes back>

Before replying, check that each file exists, is not empty and has the right
format. Reply on stdin, `herdr-peers reply --pane <pane id> <from> <id> -`,
with one line of JSON and nothing else:
{"status": "complete|partial|blocked|failed", "files": [{"path": "...", "format": "...", "bytes": 0, "sha256": "..."}], "notes": ["..."]}
No download links, task ids or voice ids in the reply.
```

The reply is a claim: verify the files yourself before using them
([../media.md](../media.md) §5).
