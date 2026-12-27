# Real-project comparison

Use a separate private session for each job. Hold back the finished photograph until the first preview has been saved. Use the same camera angle where possible.

| Trial | Request | Inspect |
| --- | --- | --- |
| Plain velvet chair | Change upholstery only | Nap, highlights, legs, carved frame and original seams |
| Striped cushion | Match stripe direction on seat and boxing | Stripe count, folds, front seam and piping |
| Floral or geometric sofa | Centre a motif and preserve contrast trim | Actual motif, scale, matching across cushions and edge clipping |

Record the first result separately from any correction. For each trial, privately note the input quality, missing information requested, time, visible errors and the reviewer's verdict. Mark each item pass, fail or unknown.

- Was the exact colourway and swatch used?
- Did the piece retain its shape, cushion count, trim, room and camera angle?
- Do motif count, orientation and placement agree with the finished piece?
- Are folds and seams plausible without bleeding or remnants of the old print?
- Would the reviewer show this preview to the customer with the physical swatch?

If a critical detail fails or cannot be checked, keep the preview internal and record why. Review recurring errors before choosing what to automate. Do not commit completed checklists or project images.


## Scale checks for v0.2

Run these cases privately with the same source photo and swatch. Check actual output against the expected behaviour.

| Case | Expected behaviour |
| --- | --- |
| Plain velvet, no measurements | Proceed immediately. Include both the missing-dimensions notice and the AI disclaimer. |
| Pattern, customer says measurements are unavailable | Generate with stated assumptions without asking again. Include both notices. |
| Only seat width supplied | Use it for the seat. Identify estimated depth and backrest dimensions separately. Include the AI disclaimer. |
| Measured 24 × 22 in back, 13.5 × 19 in repeat | Expect 1.78 × 1.16 cycles upright or 1.26 × 1.63 after a quarter turn. Check secondary motifs as well. Include the AI disclaimer. |
| Supplier lists 0 inches and 36 cm on the same axis | Flag the conflict. Seek corroboration or mark that axis approximate. Never divide by zero. |
| Several colourways on one page | Match the selected SKU to its own swatch and specs. Do not borrow a neighbouring variant's data. |
