# Visual redaction of documents and images

Visual redaction lets staff cover parts of a PDF or an image, such as a name, an
identity number or a signature, and produce a redacted copy to release. The
original file is never changed. It is provided by the Redaction plugin
(ahgRedactionPlugin, version 1.1.0).

## Who can use it

The editor is a staff tool. You need all of the following:

- to be signed in as an editor or an administrator;
- the right to edit the description the file belongs to;
- to be able to read that description under the site's access rules. Drafts,
  security classification above your clearance, donor restrictions and
  embargoes all apply, as they do elsewhere;
- the right to read the master file of the description.

Researchers and visitors cannot open the editor, the regions or the redacted
copy. The redacted copy is not published automatically: you download it and
decide what to do with it.

## Drawing redactions

1. Open the editor at `/admin/redaction/<record id>`.
2. Choose **Draw Redaction** (or press R) and drag a rectangle over the area to
   remove. For a PDF, use the page buttons to move between pages; each region
   stays on the page it was drawn on.
3. Choose **Select** (or press V) to move or resize a region. Press Delete to
   remove the selected region, or use the bin button in the region list.
4. Choose **Save Redactions** (or press Ctrl+S). Saving stores every region on
   every page. **Clear All** followed by Save removes them all.

Drawing a rectangle needs a mouse, pen or touch screen. Every other control,
including the page, zoom, save, apply and delete buttons, works from the
keyboard.

## Generating and downloading the redacted copy

Choose **Apply & Generate**. When it finishes, **Download redacted copy**
appears. The copy is generated from the master file, not from the screen image.

What the copy contains:

- **PDF**: text under a region is removed from the text layer, so it cannot be
  selected, copied or found by search; image pixels under a region are blanked;
  drawings that touch a region are removed; annotations and form fields that
  overlap a region are removed. The document title, subject, keywords, XMP
  metadata, attachments, embedded files and page thumbnails are removed from the
  copy, since they can repeat what was covered. Text outside the regions stays
  searchable. Rotated pages are handled.
- **Image** (JPEG, PNG, GIF, WebP): the pixels under each region are replaced
  with solid colour, and embedded metadata (EXIF, including the embedded
  preview) is not carried over. TIFF images are not supported yet.

If any region cannot be applied (for example it lies outside the page), no copy
is kept and you see an error, rather than a copy that is only partly redacted.

Changing, adding or removing any region discards the old copy. Choose Apply &
Generate again before downloading. The copy is kept in the site's cache folder,
so clearing the whole cache also removes it; generate it again if the download
says no copy exists.

## Checking a copy

Before releasing a PDF, open the downloaded copy and try to select or search for
a covered word. On a server, `pdftotext redacted.pdf -` should not show it.

## For administrators

PDF redaction needs Python 3 with PyMuPDF 1.23 or later on the server (tested
on 1.23.7, the Ubuntu 24.04 `python3-fitz` package, and on 1.27.2). An older
PyMuPDF is refused with "PyMuPDF 1.23.0 or later is required" before anything
is generated. PyMuPDF 1.23.x cannot remove vector drawing (outlined text, a
drawn signature): on those servers a document with vector drawing under a
region is refused as a whole and no copy is written. Newer releases such as
1.27.2 remove it. Image redaction needs the PHP GD extension.

Whenever a region cannot be applied or the library is not supported, no
redacted copy is kept and nothing is offered for download. The plugin ships an offline check:

```
php ahgRedactionPlugin/tests/redaction-check.php
```

It builds a test PDF and image, redacts them through the plugin's own code, and
confirms the covered text and pixels are gone and the originals are unchanged.
