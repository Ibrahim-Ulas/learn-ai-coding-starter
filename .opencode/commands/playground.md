---
description: Start the SlopLang playground on a port, reusing an existing server if one is already listening
---

Start the SlopLang playground. The requested port is `$ARGUMENTS`; if that is
empty, use `8080`.

These are the TCP sockets currently listening:

!`lsof -nP -iTCP -sTCP:LISTEN`

Before starting anything:

1. If the chosen port already appears in that `lsof` output, do not start a
   second server. Report which process is listening and the URL
   `http://localhost:<port>/`, then stop.

2. Otherwise start the playground in the background from the project root:

   ```bash
   uv run playground/server.py <port>
   ```

   Substitute the chosen port and run it in the background so the session is
   not blocked.

3. Report the URL and how to stop the background server.
