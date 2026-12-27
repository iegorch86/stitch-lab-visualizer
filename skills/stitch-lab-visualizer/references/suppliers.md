# Supplier intake

Use the user's exact product and colour link first. These are starting points for manual lookup when the user supplies a product code. They are not automated integrations.

| Supplier | Catalogue |
| --- | --- |
| Twenty Nine Park | https://www.twentyninepark.com/collections/ |
| Charlotte Fabrics | https://www.charlottefabrics.com/product-category/fabric/ |
| Master Fabrics | https://masterfabrics.com/en/ |
| Ennis Fabrics | https://ennisfabrics.com/ |
| Alendel | https://www.alendel.com/fabric |
| Unique Fine Fabrics | https://uniquefinefabrics.com/collections/fabric-collection |
| Kravet | https://www.kravet.com/fabric |

1. Confirm product, selected variant and colour code from the same page or supplier sheet. If a shared URL resets the colour, ask for the code or screenshot. For a collection link alone ask which fabric to use.
2. Prefer a front-facing flat full-repeat swatch over a room scene. Use a close-up for weave only. Check whether the image shows a crop, one repeat or multiple repeats. Do not assume the first thumbnail is the selected variant.
3. Record the source, SKU, colour, repeat width (H), repeat length (V), units, direction, nap and any offset or half-drop. Keep fabric width separate. Distinguish unknown values from an explicitly non-repeating axis. Convert inches to cm by multiplying by 2.54. Flag conflicting values before relying on them.
4. If access requires login, a site blocks access or the image is too small, request a user-provided swatch or screenshot with the product label and specs. Do not bypass access controls. For other suppliers and physical samples follow the same checks.

## Specification lookup for linked fabrics

Always check the selected product page for specifications, including expandable sections, a print view or a linked technical PDF. Use an available browser for dynamic content if needed. Match the heading or SKU of each specification block to the chosen swatch. Use the following field names as search hints. Page layouts can change.

| Supplier | Where to look and what to check |
| --- | --- |
| Twenty Nine Park | Parse both values from the combined Repeat line, Horizontal × Vertical. Inspect the gallery for a flat image and a finished example. |
| Charlotte Fabrics | Check Product Specs and the product PDF for Repeat and Pattern Direction. A solid may have direction without numeric repeats. |
| Master Fabrics | Open the individual product in a browser. Read Repeats H and V, Direction and Width. Cross-check metric and imperial values even when one reads zero. |
| Ennis Fabrics | Expand Product Specifications or use Print Specification Sheet. Find the exact SKU block. Repeat Width is across the roll and Repeat Length is up the roll. Check Railroaded and match the lifestyle image to the same colour code. |
| Alendel | Read Horizontal Repeat and Vertical Repeat by label, even if vertical comes first. Compare inches and centimetres. |
| Unique Fine Fabrics | Check Horizontal Repeat and Vertical Repeat near the product details. Keep the selected colour and its gallery together. |
| Kravet | Read Vertical Repeat, Horizontal Repeat, Railroaded and any match details. Check product type and units before using the values. |

Record raw values and normalize to one unit. Allow for rounding at the published precision. Treat N/A, blanks and zero as unusable for division. If values disagree, check another official source or ask for a label photo. If unresolved, continue with a clearly identified visual estimate when a usable swatch exists.

Roll size is the quantity of fabric on the roll. Fabric width is the distance between selvages. Neither determines motif size. Establish how the supplier displays the sample and how the fabric will be cut. If the roll runs horizontally across the furniture, the up-roll length repeat runs across the panel. Do not rotate an already oriented swatch twice. When uncertain, state the assumed direction.

Look for a matching manufacturer's finished example. Compare the relative scale of the dominant and secondary motifs, including spaces between them. Product photographs without known dimensions provide a visual check only. Never infer physical scale from the size of a web thumbnail.
