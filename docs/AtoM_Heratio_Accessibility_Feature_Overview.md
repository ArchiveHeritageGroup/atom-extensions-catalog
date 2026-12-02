# AHG Extensions for AtoM - Accessibility Feature Overview

**Product:** AHG Extensions for AtoM v2.8.2
**Component:** WCAG 2.1 Level AA Accessibility
**Date:** 16 March 2026
**Author:** The Archive and Heritage Group (Pty) Ltd


## What It Does

AHG Extensions for AtoM provides built-in accessibility features that ensure archival content is usable by people with disabilities, including those who use screen readers, keyboard navigation, voice control, or assistive technologies. The system conforms to the **Web Content Accessibility Guidelines (WCAG) 2.1 at Level AA** - the internationally recognised standard for web accessibility.

## Key Features

### Automatic Accessibility Enhancements
- **Global injection** - accessibility features are loaded on every page via the theme layout, requiring no per-plugin configuration
- **Auto-scoped table headers** - `scope="col"` and `scope="row"` attributes are automatically added to all data tables
- **Auto-required fields** - `aria-required="true"` is automatically set on all required form inputs
- **Auto-labelled checkboxes** - batch selection checkboxes without labels are automatically given descriptive `aria-label` attributes
- **Real-time form validation** - `aria-invalid` and `aria-describedby` attributes are dynamically synchronised with Bootstrap validation states

### Screen Reader Support
- **ARIA landmarks** - banner, main, navigation, complementary, and contentinfo roles for efficient page navigation
- **ARIA live region** - dynamic content changes (AJAX updates, notifications) are announced to screen readers
- **Collapsible facets** - filter panels expose `aria-expanded`, `aria-controls`, and `role="button"` for full state awareness
- **Semantic headings** - a main heading and its own page title on each page

### Keyboard Navigation
- **Keyboard access** - buttons, links, facets and dialogs reachable with Tab
- **Visible focus indicators** on focused elements
- **Skip navigation** - bypass repetitive header content with a single keypress
- **Escape key** - closes open modals and dropdowns
- **Keyboard shortcuts** - Ctrl+Shift+V (toggle voice), Ctrl+Shift+H (voice help)

### Visual Accessibility
- **Colour contrast** - designed for the WCAG AA minimum (4.5:1 for normal text, 3:1 for large text); action-bar buttons darken the site accent automatically so white text stays readable
- **Reduced motion** - animations and transitions are disabled for users who prefer reduced motion (`prefers-reduced-motion`)
- **High contrast mode** - borders and focus indicators are preserved in Windows High Contrast and forced-colours mode
- **Responsive design** - accessible across desktop, tablet, and mobile devices

### Voice Commands (Optional)
- **Voice navigation** - navigate pages, search, and browse by speaking commands
- **Voice dictation** - dictate into any text field with punctuation support
- **AI image description** - generate image descriptions via local LLM (LLaVA) - fully offline, no cloud dependency
- **Enable/disable** - toggle voice commands via spoken command or typed input (right-click mic button)
- **11 languages supported** - English, Afrikaans, isiZulu, isiXhosa, Sesotho, French, Portuguese, Spanish, German, and more

### Accessibility Statement
- Built-in accessibility statement page linked from the site footer
- Documents conformance status, features, known limitations, and contact information

## Compliance and Standards

| Standard | Conformance |
|----------|-------------|
| WCAG 2.1 Level A and AA | Partly conformant (self-assessment, 1 December 2026) |
| WAI-ARIA 1.1 | Used for landmarks, live regions and filter state |

No external audit has been carried out and no full conformance claim is made. The Accessibility Statement lists what was tested and what is not yet right.

## Automated Testing

A Playwright test file checks four pages with **axe-core** against WCAG 2.1 A and AA, plus seven structural checks (facet state, landmarks, live region, table scopes, reduced-motion CSS). It is run by hand, not automatically. Colour contrast, link names, ARIA attributes and page language are reported but do not fail the run.

The most recent self-assessment (1 December 2026) scanned 12 public pages and 5 staff screens with axe-core 4.13.0 and checked reflow at 320 pixels. The problems it found were fixed from version 3.121.253 onwards. A test by a person using a screen reader has not yet been done.

## Technical Requirements

- **Server:** PHP 8.3, MySQL 8, Elasticsearch 7.x
- **Browser:** Chrome 90+, Edge 90+, Safari 15+, Firefox 90+
- **Voice commands:** HTTPS required, Chrome/Edge recommended (Web Speech API)
- **AI image description:** Ollama with LLaVA:7b model (optional, runs locally)

## Who Benefits

- **Visually impaired users** - screen reader markup, alt text, colour contrast, high contrast mode
- **Motor impaired users** - keyboard navigation and voice commands
- **Cognitively impaired users** - clear headings, predictable navigation, reduced motion
- **Institutions** - a basis for meeting accessibility requirements such as the US ADA Title II web rule, Section 508 and EN 301 549, together with their own testing
- **GLAM sector** - archives, libraries, museums, and galleries serving diverse public audiences


*For technical implementation details, see the [Accessibility Statement](AtoM_Heratio_Accessibility_Statement.md).*
*For questions or feedback, contact johan@theahg.co.za.*
