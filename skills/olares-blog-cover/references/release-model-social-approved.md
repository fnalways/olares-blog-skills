# Approved release and image-model social cards

User approved both examples on 2026-11-28. Visual approval does not authorize changing live images. These extend the approved Wise family, not the rejected earlier four-card pilot.

Before producing a related card, visually inspect the corresponding PNG in `assets/social-approved/` and its self-contained editable SVG. Full article titles remain present. Poppins SemiBold, 1600 × 900, a restrained light background (release sample now `#F1F0ED`, model sample `#EAF0EB`), dark text `#182225`, Olares logo upper right.

## Release

`olares-1-12-8_social.png` and `.svg`: version and full title on the left, a large actual LarePass app-management screenshot on the right. Crop out existing screenshot padding, preserve UI and focus on the feature. Select the new release's representative feature rather than reusing LarePass regardless of content. A desktop feature may need a different image proportion. No giant version-only placeholder or detached icon as default.

## Image model / image editing

`qwen-image-2-1_social.png` and `.svg`: full title at top, real reference and actual result below, equal visual weight, clearly labeled Reference / Result with an understated directional arrow. The approved result is cropped from the article screenshot. Use the article's actual paired input/output, not newly generated proof or unrelated artwork. Preserve the result, do not retouch model quality. For model articles without an image comparison, choose relevant actual output; this example is not a universal template for text/audio models.

## Reproduction and source assets

`scripts/reproduce_release_model_social.py --output-dir /path/to/previews` reproduces these exact two approved examples from bundled sources, without workspace-specific paths or online calls. It is an example reproducer, not an automatic article-type classifier. Adapt title and asset configuration to new posts, inspect the rendered result and title fitting before use. It emits SVG; render PNG/WebP with an available SVG renderer and Poppins installed. Source screenshots and reference art are bundled beside approved examples. Use these only for these articles, not as fictional screenshots for another post.

Comparison was subsequently approved as title plus dual logos; see `comparison-social-approved.md`. Screenshot-based comparison sharing cards were rejected.
