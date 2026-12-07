# Visuals and images

Read the available `olares-blog-cover` skill for new designs or substantial design changes. This reference covers blog delivery conventions rather than duplicating a full design manual.

## Source files and edit scope

The user wants editable Figma/SVG files. Prefer existing native layers or native SVG, keep text as text, and use official vector logos. For new production, retain separate titles, branding, backgrounds and color fields where possible. If the user explicitly selects an existing raster card for publication, preserve and publish that approved artwork within scope, and state its actual format. Do not label an embedded bitmap or an older unrelated SVG as its editable source. Rebuilding editable layers is a separate production step and must preserve the approved appearance.

For color, copy or small layout adjustments, edit the corresponding native layers when available instead of regenerating the entire image. Track approval separately for title, composition, background, palette and publication. Reuse layout relationships across a series, not the same decorative motifs regardless of topic.

When referencing a style, extract visual characteristics such as palette, whitespace, font weight, and connector treatment. Do not mechanically copy green status dots, corner labels, product names, or panel layouts from the reference.

For title-readability improvements, preserve the approved background and graphics and change only the necessary typography and spacing. Keep model names and benefit wording within the same title at the same or similar size and weight, with the whole title readable as a thumbnail. Do not reduce key information to a tiny subtitle or treat the 80 px size used in one design as a universal cover rule.

## WordPress card cover

As of November 28, 2026, create one approved **1600 × 900 (16:9) design**. Do not create a 1800 × 600 wide design by default. Automatically generate a separate **1600 × 900 title-bearing social card** for each new post. Additional channel sizes require a request. The article page omits the cover. Do not repeat it at the beginning of the body.

### Active main-site compatibility contract

The Olares OS page currently fetches tagged posts from WordPress and reads `jetpack_featured_media_url`. Its frontend **unconditionally appends `_card` before the extension**. Therefore a featured filename already ending in `_card` becomes `_card_card` and breaks the main-site image. This is a current integration constraint, not a permanent brand requirement.

While that consumer remains active, upload two registered WordPress attachments using the **same 1600 × 900 artwork**:

| Role | Example filename | Usage |
| --- | --- | --- |
| Base | `article-topic-v2.webp` | Set this attachment as `featured_media` |
| Card | `article-topic-v2_card.webp` | Blog listing resolver and main-site recommendation image |

Both files must have the same extension and upload directory, with exactly one `_card` suffix on the card. The base must not end in `_card`. No separate wide artwork is needed. These are compatibility copies of one design, not two design deliverables. Do not intentionally use `_card_card` aliases as the normal publishing workflow.

1. Choose an unused, versioned base name. Upload **both** attachments before assigning the new featured image so the main site never requests a missing derivative.
2. Read back the final URLs. WordPress may add `-1`, `-scaled`, or a date directory that breaks the pairing. Verify the exact derived URL rather than assuming the submitted filename survived. If pairing fails, use a fresh base name and complete both uploads before switching the post.
3. Verify the actual `jetpack_featured_media_url` from the public post response. Append `_card` once to its filename, matching the live consumer. Fetch that exact URL and decode it as an image, checking 1600 × 900 dimensions. A 200 HTML fallback is not an image.
4. Verify the live blog listing and, for a post displayed there, the OS recommendation area. Check loaded images (`naturalWidth > 0`) and visual appearance. If the post is not in the recommendation feed, verify the derived URL without adding `official-recommend` just to test it.
5. A cache-busting URL does not prove the ordinary URL is fixed. Failed image requests may be cached by the CDN. Prefer a new complete filename pair before updating the post if stale missing-image responses persist. Avoid repeated duplicate uploads.

Configure and verify OG/X metadata separately. New posts use a separately generated `article-topic-v2_social.webp` for OG/X sharing. It must display the approved sharing title prominently, plus the Olares logo, with restrained brand styling. The sharing title can differ from the H1 or SEO title when approved. Do not default OG/X to the minimal blog cover. Image-only replacements preserve existing social choices unless changing them is in scope. Featured media, listing images, and social images are separate references, so do not assume they must share one attachment ID.

### If the main-site consumer is removed or fixed

Once the recommendation component is actually removed, or it uses the returned image URL without blindly appending `_card`, single-card delivery can resume: upload `article-topic-v3_card.webp` and set it directly as featured media. A possible future removal is not evidence that the dependency has gone away. Verify the consuming implementation once when switching modes, record that change, and then stop creating compatibility base copies. Do not delete or migrate historical pairs incidentally.

### Default automatic social card

For application introduction social cards, use the approved Wise screenshot-led layout in `olares-blog-cover/references/app-social-approved.md`. Open the bundled approved PNG and use `scripts/compose_app_social.py`: full title above a large real interface crop, pale cool-gray background, Olares logo at upper right. Keep the title intact. The old title-only generator and the four icon-led pilot layouts were rejected and are not defaults. Release and image-model posts also have approved examples in `olares-blog-cover/references/release-model-social-approved.md`: representative feature UI for releases, real input/result pairs for image models.

For comparison social cards, read and open the [2026-12-07 approved, published examples](../../olares-blog-cover/references/comparison-social-approved.md). They use an approved sharing title, the Olares wordmark and topic-specific composition, without application logos. The terminal-input, musical-staff and memory-highlight cards are distinct examples, not interchangeable backgrounds. The November dual-logo social layout is historical. Keep application logos available for comparison blog covers. Use varied appropriate palettes rather than making every card pale blue or warm ivory. Other article types retain their own references. Design approval does not authorize live replacement. Inspect the actual image at full and thumbnail sizes before upload.

The blog cover and social card have distinct jobs: the cover is a simple topic identifier, the social card carries the title when shared outside the site. Follow Tailscale only for clear information hierarchy and repeatable templating, not its colors or geometric patterns. Wire the social attachment into both OG and X settings and verify the actual output. Do not change main-site image pairing or featured media to attach the social card. Historical social images are changed only within an authorized update scope.

### Current cover direction

The November 27–28 approved pilot uses a minimal identifier instead of repeating the whole article title: Olares logo plus version number for releases, two official logos/names for comparisons, the official app logo/name for introductions, and model name/version for model posts. Relevant article screenshots or simple diagrams may be reused when useful. Use varied restrained backgrounds, avoiding uniform yellow/cream styling and Tailscale's signature geometry or brand colors. This supersedes the earlier full-title default for new covers, without authorizing changes to historical posts. Keep editable sources and inspect the cover beside the actual card title and excerpt.

For release covers, the December 1 refinement in `olares-blog-cover/references/release-cover-approved.md` supersedes the version-only pilot: retain a clear version, add relevant real UI and restrained contextual background line art. It does not change the independent social-card direction.

## Inline images and captions

- Give each image one main point. A conceptual diagram should explain relationships without carrying the test device's complete hardware specification. Keep device configuration and resource figures in the text or relevant screenshots.
- Keep diagram text, nodes, and arrows editable. Preserve real screenshots rather than regenerating their values or state with an image model.
- Make titles, nodes, and labels readable at the actual article width. Split an overcrowded image or remove nonessential detail instead of merely shrinking type.
- A caption states the fact or significance readers should see in the image. Use a short, complete, natural sentence without repeating a subheading or describing production work. Clearly distinguish a conceptual architecture illustration from a screenshot of an actual run.
- Alt text describes the image's information in context. The caption explains its relationship to the article. Do not turn either into a keyword list.
- Place images near the first discussion of their subject. Images inside ordered lists must not interrupt numbering. The cover is usually not repeated in the body.

## Export and verification

### Lossless WebP for screenshots

For PNG interface screenshots, prefer Google's `cwebp` CLI (libwebp) to produce lossless WebP before uploading. Preserve the screenshot's dimensions, composition, and text. This is a format conversion; use the original screenshot as input.

```bash
cwebp -lossless -z 9 -exact "input.png" -o "output.webp"
```

`-exact` preserves RGB values in transparent pixels as well. Use the installed `cwebp` from PATH; Decode the input and output with Pillow, convert both to RGBA, and compare dimensions and pixel bytes:

```python
from PIL import Image

with Image.open("input.png") as source, Image.open("output.webp") as converted:
    original = source.convert("RGBA")
    result = converted.convert("RGBA")
    assert original.size == result.size
    assert original.tobytes() == result.tobytes()
```

Compare file sizes and use the WebP when it is smaller. Record actual savings rather than assuming a fixed compression ratio. If WordPress processes the uploaded file, verify the served full-size asset again before claiming pixel-identical output. Keep the original media for rollback, preserve alt text/captions, and confirm responsive sizes, width/height, and lazy loading in the rendered body. For detailed interface screenshots, link the image to its full-size media file so readers can inspect the text on a phone.

### Export checks

Record the Figma file key, the node ID for each size, and the approved version. Read the latest nodes and export at original dimensions. Do not crop an editor screenshot into a production asset. When tool limits prevent export, use the normal export function in an existing authenticated browser and briefly explain the fallback.

Inspect the actual exports for correct dimensions, loaded fonts, uncropped text and logos, and consistent content across sizes. Use site-supported WebP, PNG, or JPEG for production. Conversion must preserve composition and text. Retain SVG/Figma sources for editing. Upload SVG only if supported by the site, without changing security settings to allow it.

After uploading, read the actual URLs, filenames, and dimensions to ensure WordPress has not added a collision suffix that breaks `_card`. Retain older media for rollback unless the user requests cleanup. Do not delete historical assets incidentally.
