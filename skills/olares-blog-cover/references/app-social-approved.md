# Approved application social card: Wise

Approved by the user on 2026-11-28. This applies to **application introduction social cards**, not minimal blog covers or all article types. It is a local design approval, not permission to replace live images.

Before producing another application social card, open `assets/social-approved/wise_social.png` visually. The self-contained `wise_social.svg` preserves the approved composition and editable title. `wise-interface.png` is the actual article screenshot used in this example. These files travel with the skill, so no previous chat or workspace output directory is required.

## Composition to preserve

- 1600 × 900, pale cool gray background `#E9EDEF`, dark title `#182225`.
- Full approved title above a large real interface screenshot. Poppins SemiBold, approximately 76 px, two natural lines for the Wise title. Avoid truncation. Longer titles require refitting and visual inspection.
- Title starts at x=88, baselines y=202 and 293. Olares logo top right, x=1350, y=56, size162 ×40, preserving its aspect ratio.
- Screenshot begins at x=88, y=358, width1424. It fills the lower field and extends below the canvas. The crop shows the collection name, sidebar, and actual saved PDF/video/article items. Do not shrink the whole desktop into unreadable decoration.
- No standalone oversized app icon, category badge, extra tagline, footer divider, decorative geometry or arbitrary palette randomization.

For another application, use that article's actual screenshot and choose a crop that communicates what the app does. Do not reuse Wise's interface as another app's content or recreate UI with generated text. Variation should come from the real interface and its content, while this layout stays recognizable. If there is no usable screenshot, propose a relevant alternative rather than silently reverting to a rejected icon card.

## Reproduction

Use `scripts/compose_app_social.py` with title, screenshot and a Poppins SemiBold font path. Optional `--background` permits restrained variation, stable per article; see `comparison-social-approved.md` for the approved palette direction. The Wise example itself keeps its cool-gray background. For this example pass `--title-lines 'Wise: A Personal Library|on Your Own Cloud'`. The script embeds the screenshot as PNG because the available SVG renderer did not reliably display embedded WebP. It embeds the Olares logo from the skill's assets and exports editable SVG. Render with an available SVG renderer, then inspect full size and thumbnail before delivery. Do not assume export success means screenshot visibility.

The screenshot is a raster layer, title remains editable text. Font is not embedded. Keep PNG preview and SVG source. OG/X upload and filename compatibility follow the blog skill, independently of featured images.

## Rejected directions

The plain title-only gray social card and the four-way release/comparison/app/model pilot were explicitly rejected. In particular, a large title on a flat pastel field beside a detached app icon is **not** the approved application direction. Do not treat the four unapproved layouts as defaults for other article types. Do not alter the separate minimal blog-cover rules because of this social-card feedback.
