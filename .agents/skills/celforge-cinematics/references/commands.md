# Run inside the project with target/release on PATH

Send one JSON object per line to celforge. In MCP use the same fields as arguments to the named tool. Run references/light.jsonl in a new directory with celforge on PATH. It writes portrait-light.png and light.cine. Use a new path or reopen before saving over an existing document.

Set cinema true on each shot request. Frame indices start at zero. Open an existing file with {"cinema":true,"open":"examples/last-train.cine"}. Inspect with {"tool":"inspect","cinema":true}. Replace one named layer with {"cinema":true,"base":0,"patch":{"layer":{"name":"glint","z":1,"paint":[["line","fff8cf",[401,293,403,293]]]}}}. Other patch keys replace whole shot fields. Check the receipt before the next edit. Undo with {"cinema":true,"base":1,"history":"undo"}. Save with {"cinema":true,"save":"take.cine"}.

Request {"tool":"view","cinema":true,"frame":120,"pass":"light","rect":[240,220,250,180],"path":"light.png"}. Other passes are beauty, albedo, depth, normal and physics. A CLI path needs a real viewer. MCP returns a PNG block. Export with {"tool":"export","cinema":true,"path":"take.apng","sequence":true} to a fresh destination.

For study lookup use {"tool":"inspect","refs":{"tag":"hair"}} then {"tool":"view","ref":"met-437438"}. Set CELFORGE_REFS to this skill's references/refs directory when using a standalone installation. See CINEMA.md for fields and limits.

For a person use the mesh field described in CINEMA.md. Inspect returns mesh names and counts. Use pass mesh for the actual triangle overlay.


For locomotion, send `{"tool":"inspect","help":"biped"}` outside a shot. See [gait.md](gait.md) for connected mesh binding, contact checks and the runnable rehearsal. The existing preset command only moves anchors.
