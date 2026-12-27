# Stitch Lab Fabric Visualizer

Preview a customer's furniture in a chosen fabric using a photo and a supplier link or swatch. The skill guides an image-capable assistant through fabric identification, pattern scale, editing and visual inspection.

**v0.2 · Phase 1 · Field testing** — This repository contains a portable skill and an optional Python 3 calculator. It has no paid API dependency. Image editing, browsing and usage limits depend on your host. A text-only agent can prepare an edit brief. A standalone renderer and plugin are outside this release.

## Try a project

Attach a clear photo of the whole piece and a flat swatch or exact product link. Include the colour code when available. For a patterned fabric, a seat measurement between seams and a photo showing a full repeat are useful.

> Preview this fabric on the seat and inside back only. Keep the wood, outside back and contrast piping unchanged. The seat is 24 inches wide between the seams. Centre the motif.

For a second option, attach another swatch and ask for the same view. Check the preview against the physical fabric before showing a customer. Generated images can change construction details, scale and colour.

## What happens without measurements?

The assistant checks supplier specifications first. For a pattern, it may ask once for a useful measurement. If you do not have it, say “Please estimate” and the preview continues. Plain fabrics need no sizing question. The caption identifies estimates and states when no furniture dimensions were provided.

Every preview includes this reminder, even when all measurements are available.

> This AI visualization is a guide. The finished piece may differ in colour, texture, pattern scale and placement. Please confirm the fabric with a physical sample.

## Use the skill

The portable folder is [skills/stitch-lab-visualizer](skills/stitch-lab-visualizer). Keep its contents together. For a quick trial, give a capable agent access to this folder and ask it to follow [SKILL.md](skills/stitch-lab-visualizer/SKILL.md).

**ChatGPT workspace** — Download and extract this repository. Zip just the stitch-lab-visualizer skill folder inside skills, keeping SKILL.md, agents, references and scripts together. In Skills choose Add → Upload, review the package and install it. From Created by me, use Share to select a teammate. They can install it from Shared with me. Availability depends on workspace settings.

**Codex or Claude Code** — From the repository root, choose one project destination below. Run only the matching command. Replace the destination with your project path if installing elsewhere. These examples skip existing installations.

```sh
# Codex
mkdir -p .agents/skills && test ! -e .agents/skills/stitch-lab-visualizer && cp -R skills/stitch-lab-visualizer .agents/skills/
# Claude Code
mkdir -p .claude/skills && test ! -e .claude/skills/stitch-lab-visualizer && cp -R skills/stitch-lab-visualizer .claude/skills/
```

Start a new session in that project and request Stitch Lab Visualizer. No MCP server is required. The skill asks before installing tools or connecting a new service. Confirm its permissions, costs and data handling first.

## Pattern scale

Use one unit for all values. Width and height describe the finished panel (use depth for a seat). Horizontal and vertical describe the fabric repeat across and up the roll. Add --rotate for a confirmed quarter turn. Omit unknown axes.

```sh
python3 skills/stitch-lab-visualizer/scripts/repeats.py --width 24 --height 18 --horizontal 10 --vertical 6
python3 -m unittest discover -s tests -v
```

Expect 2.4 repeats across and 3 along. This estimates visible cycles, not yardage or guaranteed image accuracy.

## Supplier references and testing

The [supplier guide](skills/stitch-lab-visualizer/references/suppliers.md) covers specification lookup for seven suppliers, unit checks, secondary photos and uploaded samples. Access varies by product. Use the [private trial checklist](tests/TRIALS.md) to compare real projects before building a plugin.

Keep all customer pictures, supplier swatches, private links and results outside this public repository. Use synthetic measurements in code tests.

## License

[MIT](LICENSE) © 2026 IG Team Inc. The license covers this repository's original work. Customer photos, fabric designs and supplier assets remain with their respective owners.
