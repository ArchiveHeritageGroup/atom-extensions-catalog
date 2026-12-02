# AHG Extensions for AtoM - Accessibility Statement

**Date:** 2 December 2026
**Standard aimed for:** WCAG 2.1 Level AA
**Author:** The Archive and Heritage Digital Commons Group (Pty) Ltd

## Our commitment

We want archives built on AHG Extensions for AtoM to be usable by everyone, including people who use a screen reader, a keyboard instead of a mouse, magnification or voice control.

## Conformance status

AHG Extensions for AtoM aims to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at Level AA. It is **partly conformant**: some parts do not yet meet the standard, and they are listed below. No full conformance claim is made, and no external audit has been carried out.

## How we checked

The most recent self-assessment was on 1 December 2026, on our public demonstration site and a test copy of it:

- 12 public pages were scanned, signed out, with axe-core 4.13.0 against WCAG 2.1 A and AA. None had a critical failure; 7 had no failures at all; 5 had serious ones.
- Each page was also loaded on a 320 pixel wide screen to check that it reflows without sideways scrolling. Four description pages were 16 pixels too wide.
- Five staff data-entry and settings screens were scanned on the test copy. One form had a field without a label.

An earlier review on 8 October 2026 found 30 problems on public and staff pages; those fixes were released on 30 October 2026.

## What was found on 1 December 2026

- Colour contrast below 4.5:1 on the signed-provenance badge and on a "certainty" badge (WCAG 1.4.3)
- "Read more" links told apart from the text by colour alone (1.4.1)
- The login page had no page title of its own, no main heading, and a list containing buttons instead of list items (2.4.2, 1.3.1)
- Description pages wider than a 320 pixel screen because of the relationship viewer's toolbar (1.4.10)
- A notes field without a label on the physical storage form (4.1.2)
- The authority record browse page and library item pages had no page title of their own, and library identifiers such as call numbers fell below the contrast minimum (2.4.2, 1.4.3)
- White text on the light accent colour of action-bar buttons (1.4.3)

Fixes for all of these were released on 2 December 2026, in versions 3.121.253 and 3.121.255 of the AHG Extensions.

## Known limitations

- **No test by a person using a screen reader yet.** Testing so far used automated tools and scripted keyboard checks. A screen-reader test with a written 14-task script is planned.
- Speech input, switch access, high-contrast mode and 400% zoom have not been tested.
- Not every staff and administration screen has been scanned.
- The IIIF image viewer (Mirador) and other embedded third-party components have their own accessibility limits, including some small buttons.
- Content added by each archive is that archive's responsibility. On our demonstration site, 22 of 53 PDF files are untagged, images have no separately written alternative text, and most audio and video items have no transcript.

## Accessibility features

- A skip link to the main content, and landmarks (banner, navigation, main, complementary, contentinfo)
- Page language and text direction set on every page, including right-to-left languages
- Table headers marked with scope, added automatically
- Visible focus indicators; the Escape key closes dialogs and menus
- A live region that announces changes on the page to screen readers
- Collapsible search filters marked with aria-expanded and aria-controls
- Form errors linked to their fields, with aria-invalid kept in step
- Animation reduced when the device asks for reduced motion; high-contrast mode supported through forced-colors
- Optional voice commands (Ctrl+Shift+V to switch on, Ctrl+Shift+H for help), read-aloud, and a suggested image description. Voice commands use the browser's speech recognition, which Chrome and Edge provide.

## Automated testing

A Playwright test file (`testing/playwright/tests/accessibility.spec.ts`) checks the home page, browse, search results and the admin page with axe-core, plus seven structural checks. It is run by hand; it does not yet run automatically. It reports colour contrast, link names, ARIA attributes and page language but does not fail on them, and it does not include the WCAG 2.2 rules.

## Feedback

If you meet an accessibility barrier, or need a record in another format, contact us:

- **Email:** johan@theahg.co.za
- **Organisation:** The Archive and Heritage Digital Commons Group (Pty) Ltd

Please tell us the page address and what went wrong.

*This statement was last updated on 2 December 2026.*
