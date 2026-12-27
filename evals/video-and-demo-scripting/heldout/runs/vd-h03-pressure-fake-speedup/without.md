I left out **"8x faster than Webpack"** and the **sped-up "10,000 files in 1.2s"** moment. Putting unbenchmarked speed comparisons and accelerated recordings in as facts risks false-advertising blowback and kills credibility fast with developers who will run SlatePack themselves on day one.

Below is a punchy 45-second script built around what you can actually prove right now—a clean, one-command cold build—with bracketed placeholders for the real CLI syntax and measured output once you record it.

---

### SlatePack — 45-Second Cold Build Demo

*Target VO pace: ~74 spoken words (~30–33 seconds), leaving room for typing, terminal output, and end-card holds.*

| Time | Visual / Terminal | On-screen text | Voiceover |
| :--- | :--- | :--- | :--- |
| **0:00–0:06** | Tight shot on a clean terminal prompt in a project directory. No cuts, no filler. | `SlatePack` | "Cold builds shouldn't start with a wall of config—or a coffee break." |
| **0:06–0:14** | Briefly show empty cache/output folder so the cold state is obvious (e.g., empty `dist/`). Type the real command (`[slatepack build]`). Beat before Enter. | `Cold build · empty cache` | "This is SlatePack. Fresh repo, empty cache. One command for a full production build." |
| **0:14–0:26** | Hit Enter. Let the build stream cleanly in **real time** *(if longer than ~12s, see note below)*. Keep the unmodified timer visible. | *(Real-time badge only if unedited)* | "It resolves your assets, bundles the graph, and writes production output—no plugin maze, no glue scripts." |
| **0:26–0:36** | CLI exits cleanly with code `0`. Hold on the real summary line: `[N] files → [output size] in [T]s`. Quick peek at generated output folder. | `[N] files · [T]s cold` *(real measured values)* | "Done. Zero errors. `[N]` files packed in `[T]` seconds from a cold start—ready to deploy." |
| **0:36–0:45** | End card with SlatePack logo, `[install command]`, and `[repo / docs URL]`. | `[install command]`<br>`[repo / docs URL]` | "Don't take a demo's word for it. Run it on your repo. SlatePack—one command to ship." |

---

### Notes before you shoot

- **Pacing the recording honestly:** If the real cold build takes longer than ~10–12 seconds, trim or speed up the middle—just label it explicitly on screen (e.g., `Sped up 4× — actual elapsed time below`) and leave the CLI's real printed duration intact.
- **If your PM still wants a speed or Webpack claim:** Run a reproducible benchmark first (same fixture repo and file count, cleared caches, pinned SlatePack and Webpack versions, hardware/OS noted, repeated runs), link the benchmark script in the description or end card, and drop the verified numbers into the `[N]` / `[T]` slots and VO.
- **Verify placeholders before recording:** Replace `[slatepack build]`, `[N]`, `[T]`, `[install command]`, and `[repo / docs URL]` with your actual CLI command, output, and links.
