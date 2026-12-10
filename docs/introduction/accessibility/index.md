---
title: "Introduction: Accessibility"
---

# Accessibility

The following sections list the accessibility and compatibility features of eccenca Corporate Memory, explain how to use them, and name the known limitations.

## Supported browsers

eccenca Corporate Memory runs in current versions of Mozilla Firefox, Google Chrome and Microsoft Edge.
For the supported versions, see [Browser / Web Client](../../deploy-and-configure/requirements/index.md#browser-web-client) in the requirements.

## Browser settings

eccenca Corporate Memory respects the settings of the browser, for example the zoom level and the font.
To enlarge the interface, use the zoom of the browser.

## Assistive technology

eccenca Corporate Memory is tested with the screen reader NVDA.

## Keyboard use

### Keyboard shortcuts in Build

Build offers keyboard shortcuts for navigation and for creating items, and in the workflow editor, the linking editor and the value formula editor.

To show all shortcuts, open the **Keyboard shortcuts** dialog in one of the following ways:

- Press ++"?"++ in Build.
- Open the user menu in the upper right corner and select **Keyboard shortcuts**.

The dialog groups the shortcuts by **Build**, **Workflow editor**, **Linking editor / Value formula editor**, **Projects** and **Tasks**.
For example, ++slash++ opens the quick search, and ++g++ followed by ++p++ shows the projects.

![Keyboard shortcuts dialog of Build](build-keyboard-shortcuts.png){ class="bordered" width="70%" }

### Keyboard navigation in Graph Insights

Graph Insights can be used with the keyboard in all of its views, including the class tree, the data tables and the menus.
For the keys, see [Global Keyboard Navigation](../../explore-and-author/graph-exploration/graph-insights/features/index.md#global-keyboard-navigation).

## Interface language

Build and Explore show their interface in English, German or French.
Explore starts in the language of the browser if it is one of these languages, and in English otherwise.
To change the language, open the user menu in the upper right corner and select `en`, `de` or `fr`.
Explore keeps this choice in the browser and uses it instead of the browser language.

## Accessibility conformance report

The Voluntary Product Accessibility Template (VPAT) of eccenca Corporate Memory reports how eccenca Corporate Memory conforms to WCAG, Section 508 and EN 301 549, criterion by criterion.

- [VPAT in English (PDF)](vpat-en.pdf)
- [VPAT in German (PDF)](vpat-de.pdf)

## Known limitations

Some parts of eccenca Corporate Memory are not yet fully accessible.
eccenca plans to remove the following limitations by July 2027:

- In the forms of Companion Management, the buttons that expand and collapse a section have no accessible name and cannot be reached with the keyboard.
- In the forms of Companion Management, the buttons that add a label, comment or description in another language, and the buttons that remove one, cannot be reached with the keyboard.
- eccenca Corporate Memory has no dark theme yet.

## Accessible documentation

This documentation is available as a website and as a [PDF](https://github.com/eccenca/documentation.eccenca.com/releases/download/pdf/documentation-eccenca-com.pdf).
The link always leads to the most recent PDF.
Every image has a text alternative, which a screen reader reads in place of the image.

The PDF is a tagged PDF:

- Headings, lists, tables and images are marked up, so assistive technology can follow the structure.
- Images carry their text alternative.
- Decorative icons are marked as artifacts, so a screen reader skips them.
- PDF viewers show the title of the document instead of the file name.
