<div align="center">

# 🏛️ AtoM Extensions

**Extending Access to Memory for Modern Archives**

[![AtoM Version](https://img.shields.io/badge/AtoM-2.8.x--2.10.x-blue.svg)](https://www.accesstomemory.org/)
[![PHP Version](https://img.shields.io/badge/PHP-8.3-purple.svg)](https://php.net/)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-green.svg)](LICENSE) [![Docs licence](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-docs)
[![Plugins](https://img.shields.io/badge/Plugins-120-orange.svg)](#-available-extensions)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952b3.svg)](https://getbootstrap.com/)
[![Laravel](https://img.shields.io/badge/Laravel-Query%20Builder-red.svg)](https://laravel.com/)

**The most comprehensive extension suite for AtoM archival software**

[Installation](#-installation) • [Feature Comparison](#-feature-comparison) • [Extensions](#-available-extensions) • [Compliance](#-compliance-support) • [Documentation](#-documentation)

---

**Built by [The Archive And Heritage Digital Commons Group](https://theahg.co.za)**

</div>

---

## 🎯 What is AtoM?

**AtoM (Access to Memory)** is an open-source, web-based archival description application developed by Artefactual Systems. It's trusted by national archives, universities, and cultural institutions worldwide.

---

## 📊 Feature Comparison

### Base AtoM Features (Native)

| Feature | Description | Status |
|---------|-------------|:------:|
| **Archival Description** | | |
| ISAD(G) Templates | International Standard Archival Description | ✅ |
| RAD Templates | Rules for Archival Description (Canadian) | ✅ |
| DACS Templates | Describing Archives: A Content Standard (US) | ✅ |
| Dublin Core Templates | Simple metadata standard | ✅ |
| MODS Templates | Metadata Object Description Schema | ✅ |
| Multi-level Descriptions | Fonds → Series → Files → Items | ✅ |
| Hierarchical Browse | Tree-view navigation | ✅ |
| | | |
| **Authority Records** | | |
| ISAAR(CPF) | Corporate bodies, Persons, Families | ✅ |
| Actor Relations | Relationships between authorities | ✅ |
| Maintenance History | Track changes to authorities | ✅ |
| | | |
| **Archival Institutions** | | |
| ISDIAH | Repository descriptions | ✅ |
| Contact Information | Address, phone, email, hours | ✅ |
| Holdings Statistics | Collection counts | ✅ |
| | | |
| **Functions** | | |
| ISDF | Functions/activities descriptions | ✅ |
| Function Relations | Link functions to records | ✅ |
| | | |
| **Access Points** | | |
| Subject Terms | Controlled vocabulary subjects | ✅ |
| Place Terms | Geographic access points | ✅ |
| Name Access Points | Link to authority records | ✅ |
| Genre Terms | Material types | ✅ |
| | | |
| **Digital Objects** | | |
| File Upload | Images, PDFs, audio, video | ✅ |
| Thumbnail Generation | Automatic derivatives | ✅ |
| Compound Objects | Multi-page documents | ✅ |
| External Links | URI references | ✅ |
| | | |
| **Import/Export** | | |
| CSV Import | Bulk data loading | ✅ |
| EAD 2002 Import/Export | Encoded Archival Description | ✅ |
| EAD3 Export | Latest EAD version | ✅ |
| Dublin Core Export | Simple XML | ✅ |
| MODS Export | Library metadata | ✅ |
| SKOS Export | Taxonomy terms | ✅ |
| Clipboard Export | Select and export | ✅ |
| | | |
| **Search & Discovery** | | |
| Elasticsearch | Full-text search | ✅ |
| Faceted Search | Filter by repository, date, subject | ✅ |
| Advanced Search | Boolean operators | ✅ |
| Browse by Repository | Institution grouping | ✅ |
| | | |
| **User Management** | | |
| User Accounts | Login/registration | ✅ |
| User Groups | Role-based permissions | ✅ |
| LDAP Integration | Enterprise authentication | ✅ |
| Two-Factor Auth | OTP security | ✅ |
| | | |
| **Administration** | | |
| Taxonomy Management | Edit controlled vocabularies | ✅ |
| Static Pages | Custom content pages | ✅ |
| Theming | Customize appearance | ✅ |
| Multi-language | Interface translation | ✅ |
| OAI-PMH | Harvesting protocol | ✅ |
| Accessions | Acquisition records | ✅ |
| Deaccessions | Disposal records | ✅ |
| Physical Storage | Location tracking | ✅ |
| Jobs | Background processing | ✅ |

---

### AtoM Extensions Adds

| Feature | Base AtoM | + Extensions |
|---------|:---------:|:------------:|
| **User Interface** | | |
| Modern Bootstrap 5 UI | ❌ | ✅ |
| Responsive Mobile Design | Partial | ✅ Full |
| Dark Mode Support | ❌ | ✅ |
| Drag-and-Drop Landing Pages | ❌ | ✅ |
| Display Profile System | ❌ | ✅ |
| | | |
| **Architecture** | | |
| Laravel Query Builder | ❌ | ✅ |
| Extension Manager CLI | ❌ | ✅ |
| Database-driven Plugin System | ❌ | ✅ |
| PHP 8.3 Optimized | Partial | ✅ Full |
| | | |
| **Security & Compliance** | | |
| Security Classification (5 levels) | ❌ | ✅ |
| GDPR Compliance Tools | ❌ | ✅ |
| POPIA Compliance Tools | ❌ | ✅ |
| CCPA Compliance Tools | ❌ | ✅ |
| PIPEDA Compliance Tools | ❌ | ✅ |
| LGPD Compliance Tools | ❌ | ✅ |
| PAIA Request Management | ❌ | ✅ |
| DSAR Management | ❌ | ✅ |
| Data Breach Register | ❌ | ✅ |
| Consent Management | ❌ | ✅ |
| Comprehensive Audit Trail | ❌ | ✅ |
| | | |
| **GLAM Sector Support** | | |
| Archives (ISAD/EAD) | ✅ | ✅ Enhanced |
| Libraries (RDA/MARC) | Partial | ✅ Full |
| Museums (Collections Procedures) | ❌ | ✅ |
| Museums (CCO) | ❌ | ✅ |
| Galleries (CCO/CDWA) | ❌ | ✅ |
| Digital Asset Management | ❌ | ✅ |
| Unified GLAM Browse | ❌ | ✅ |
| | | |
| **Heritage & Finance** | | |
| GRAP 103 Heritage Accounting | ❌ | ✅ |
| IPSAS 17 (International) | ❌ | ✅ |
| FRS 102 (UK) | ❌ | ✅ |
| GASB 34 (USA) | ❌ | ✅ |
| FASAB (USA Federal) | ❌ | ✅ |
| AASB 116 (Australia) | ❌ | ✅ |
| PSAB/PS 3150 (Canada) | ❌ | ✅ |
| Asset Valuation & Depreciation | ❌ | ✅ |
| Insurance Management | ❌ | ✅ |
| 10 Accounting Standards | ❌ | ✅ |
| | | |
| **Research & Access** | | |
| Research Portal | ❌ | ✅ |
| Researcher Workspace | ❌ | ✅ |
| Reading Room Booking | ❌ | ✅ |
| Access Request Workflow | ❌ | ✅ |
| Embargo Management | ❌ | ✅ |
| | | |
| **Collection Management** | | |
| Donor Agreement Tracking | ❌ | ✅ |
| Donor Reminders | ❌ | ✅ |
| Condition Assessment | ❌ | ✅ |
| Conservation Tracking | ❌ | ✅ |
| Condition Annotator | ❌ | ✅ |
| Provenance Research | ❌ | ✅ |
| Vendor/Supplier Management | ❌ | ✅ |
| | | |
| **Advanced Features** | | |
| IIIF Deep Zoom Viewer | ❌ | ✅ |
| 3D Model Viewer | ❌ | ✅ |
| 3D Thumbnail Generation | ❌ | ✅ |
| Records in Contexts (RiC) | ❌ | ✅ |
| Graph Visualization | ❌ | ✅ |
| AI Entity Extraction (NER) | ❌ | ✅ |
| Automated Backups | ❌ | ✅ |
| TIFF to PDF/A Merge | ❌ | ✅ |
| Metadata Extraction (EXIF/IPTC/XMP) | ❌ | ✅ |

---

### Why Both Together?

**AtoM** = Rock-solid archival foundation trusted by national archives, universities, and cultural institutions worldwide.

**AtoM Extensions** = Enterprise features, multi-sector support, regulatory compliance, modern UI, and AI capabilities.

---

## 📊 Architecture
```
┌─────────────────────────────────────────────────────────────────┐
│                     AtoM 2.10 BASE (Symfony 1.x)                │
├─────────────────────────────────────────────────────────────────┤
│  LAYER 1: atom-framework (REQUIRED)                             │
│  ├── Laravel Query Builder (Illuminate\Database)                │
│  ├── Extension Manager CLI                                      │
│  ├── Base Repository/Service Classes                            │
│  └── Helper Utilities                                           │
├─────────────────────────────────────────────────────────────────┤
│  LAYER 2: atom-ahg-plugins (120 plugins + generated runtime)    │
│  ├── ahgThemeB5Plugin (Required - Locked)                       │
│  ├── ahgSecurityClearancePlugin (Required - Locked)             │
│  └── [34 Optional Plugins...]                                   │
├─────────────────────────────────────────────────────────────────┤
│  Optional: the AHG AI gateway, used by ahgAIPlugin for NER,     │
│  summaries, translation and OCR                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Repository Structure

| Repository | Purpose | Type |
|------------|---------|------|
| [atom-framework](https://github.com/ArchiveHeritageGroup/atom-framework) | Core Laravel foundation, CLI, services | Required |
| [atom-ahg-plugins](https://github.com/ArchiveHeritageGroup/atom-ahg-plugins) | All 120 AHG plugins | Plugin Collection |
| [atom-extensions-catalog](https://github.com/ArchiveHeritageGroup/atom-extensions-catalog) | Documentation & plugin registry | Catalog |

> **Note:** This catalog repository contains documentation and the plugin registry manifest (`catalog.json`).
> All code lives in the respective repositories above. The former SDK repositories, atom-ahg-python and atom-client-js, are archived; the Python helpers now ship inside ahgAIPlugin.

---

## ⚡ Installation

### Before you install: pick the right route

There are three different things you can install, and they are not interchangeable:

| You have | You want | Route |
|----------|----------|-------|
| An existing AtoM 2.9 or 2.10 site | Some AHG plugins on it | **Plugins onto existing AtoM**: the [Git Clone](#git-clone-manual-install) steps below, or a packaged plugin from the [downloads page](https://github.com/ArchiveHeritageGroup/atom-ahg-plugins/blob/main/docs/plugins/README.md). Never the `complete` package mode, which brings its own AtoM. |
| A new, empty server | AtoM with the AHG plugins | Stock AtoM 2.10.2 installed per the [official instructions](https://www.accesstomemory.org/en/docs/2.10/admin-manual/installation/ubuntu/), then the [Git Clone](#git-clone-manual-install) steps below. |
| Either | Heratio, the separate Laravel application | Not covered here: Heratio has its own documentation. |

Rules that hold on every route:

- **Base AtoM is never changed.** The installer leaves AtoM's own files as upstream ships them. Never run `bin/install --with-base-patches` and never copy anything from `atom-framework/patches/` over AtoM; see [Installation](docs/install/INSTALLATION.md#base-atom-is-never-modified).
- **Never pipe a script from the network into a root shell.** Download it, read it, then run it.
- Install on a staging copy first, with a backup of the database and the uploads, and know how you would roll back before you start.
- Install a named release tag rather than whatever is newest, so you know exactly what you put on the server.

### Packaged installs (not published at present)

Earlier versions of this page described an APT repository, a setup script and `.deb` downloads. None of them is published at present: the repository address returns 404 and current framework releases carry no packages. Use the Git Clone route below. The packaging sources remain in [`atom-framework/packaging`](https://github.com/ArchiveHeritageGroup/atom-framework/tree/main/packaging) for anyone who builds their own.

---

### Git Clone (Manual Install)

For development or custom deployments:

---

### Prerequisites

#### Core (Required)

| Component | Minimum | Recommended | Purpose |
|-----------|---------|-------------|---------|
| **AtoM** | 2.9 | 2.10.2 | Base archival software (2.8 is not supported: it runs on PHP 7.4) |
| **PHP** | 8.1 | 8.3 | Runtime (with extensions: mysql, xml, mbstring, curl, gd, zip, intl, xsl, opcache, apcu) |
| **MySQL** | 8.0 | 8.0+ | Database |
| **Elasticsearch** | 6.8 | 7.10 | Search engine (ES 8.x is not supported by AtoM 2.10) |
| **Nginx** | 1.18+ | latest | Web server |
| **Gearman** | 1.1+ | latest | Job server for background tasks |
| **Composer** | 2.x | latest | PHP dependency manager |
| **Node.js** | 16.x | LTS (20.x+) | Asset building |
| **Git** | 2.x | latest | Version control |
| **Python** | 3.10 | 3.12 | AI features, scripting |

#### Media Processing (Required)

| Component | Purpose |
|-----------|---------|
| **ImageMagick** | Image processing, thumbnail generation |
| **FFmpeg** | Audio/video processing, derivatives |
| **Ghostscript** | PDF rendering, conversion |
| **Poppler-utils** | PDF text extraction (pdftotext) |

#### AI & Processing (Optional — needed by AI plugins)

| Component | Purpose | Used By |
|-----------|---------|---------|
| **Tesseract OCR** | Optical character recognition | ahgAIPlugin, ahgIngestPlugin |
| **GNU Aspell** | Spell checking | ahgAIPlugin |
| **PyMuPDF** (pip) | PDF redaction, manipulation | ahgPrivacyPlugin |
| **spaCy** (pip) | Named Entity Recognition | ahgAIPlugin |
| **Argos Translate** (pip) | Offline machine translation | ahgAIPlugin, ahgTranslationPlugin |
| **Pillow** (pip) | Image processing | ahgAIPlugin |
| **OpenCV** (pip) | Face detection, image analysis | ahgAIPlugin |

#### Digital Preservation (Optional — needed by preservation plugins)

| Component | Purpose | Used By |
|-----------|---------|---------|
| **Siegfried** | Format identification (PRONOM) | ahgPreservationPlugin |
| **ClamAV** | Virus scanning | ahgPreservationPlugin, ahgIngestPlugin |
| **BagIt** (pip) | Archival packaging | ahgPreservationPlugin |

#### 3D Processing (Optional — needed by 3D plugin)

| Component | Purpose |
|-----------|---------|
| **Blender** | 3D rendering, thumbnail generation |
| **MeshLab** | 3D mesh processing, conversion |

#### Optional Services

| Component | Purpose |
|-----------|---------|
| **Redis** | Caching (recommended for production) |
| **Memcached** | Caching (alternative to Redis) |
| **Cantaloupe** | IIIF image tile server |
| **Ollama** | Local LLM for AI suggestions |

📖 **[See INSTALLATION.md for complete step-by-step instructions →](INSTALLATION.md)**

---

### Git Clone
```bash
cd /path/to/your/atom

# 1. Clone repositories
git clone https://github.com/ArchiveHeritageGroup/atom-framework.git
git clone https://github.com/ArchiveHeritageGroup/atom-ahg-plugins.git

# 2. Install system dependencies (requires sudo)
sudo bash atom-framework/bin/install-deps          # Required only
sudo bash atom-framework/bin/install-deps --all    # Required + optional (AI, preservation, 3D)

# 3. Install PHP dependencies
cd atom-framework && composer install && cd ..

# 4. Check all dependencies are satisfied
bash atom-framework/bin/check-dependencies

# 5. Install framework (DB tables, symlinks, plugins). Base AtoM is left unchanged.
#    Never add --with-base-patches: it modifies AtoM's own files.
bash atom-framework/bin/install

# 6. Restart and verify
sudo systemctl restart php8.3-fpm
php bin/atom framework:version
php bin/atom extension:discover
```

> **Selective install:** You can install optional dependency groups individually:
> ```bash
> sudo bash atom-framework/bin/install-deps --ai         # AI/NLP: spaCy, PyMuPDF, Tesseract, etc.
> sudo bash atom-framework/bin/install-deps --preserve   # Siegfried, ClamAV, BagIt
> sudo bash atom-framework/bin/install-deps --3d         # Blender, MeshLab
> ```

---

## 📦 Available Extensions

### Required (Core - Locked) 

| Extension | Description |
|-----------|-------------|
| **ahgThemeB5Plugin** | Bootstrap 5 responsive theme |
| **ahgSecurityClearancePlugin** | Security classification (Public to Top Secret) |

### GLAM Sector Plugins

| Extension | Description | Standards |
|-----------|-------------|-----------|
| **ahgLibraryPlugin** | Library cataloging | RDA, MARC21 |
| **ahgMuseumPlugin** | Museum cataloging | CCO, Collections Procedures |
| **arGalleryPlugin** | Visual arts/gallery | CCO, CDWA |
| **ahgDAMPlugin** | Digital Asset Management | Dublin Core, IPTC |

### Research & Access

| Extension | Description |
|-----------|-------------|
| **ahgResearchPlugin** | Researcher portal, workspace, reading room booking |
| **ahgAccessRequestPlugin** | Access request workflow management |

### Compliance & Governance

| Extension | Description |
|-----------|-------------|
| **ahgPrivacyPlugin** | Multi-jurisdiction privacy (GDPR, POPIA, CCPA, PIPEDA, LGPD) |
| **ahgHeritageAccountingPlugin** | Heritage asset accounting (10 standards) |
| **ahgExtendedRightsPlugin** | Rights statements & embargo management |

### Utilities

| Extension | Description |
|-----------|-------------|
| **ahgBackupPlugin** | Automated backup & restore |
| **ahgAuditTrailPlugin** | Comprehensive audit logging |
| **ahgDisplayPlugin** | Display profiles & viewing modes |
| **ahgDonorAgreementPlugin** | Donor agreements with reminders |
| **ahgVendorPlugin** | Vendor/supplier management |
| **ahgConditionPlugin** | Condition assessment & conservation |
| **ahgLandingPagePlugin** | Drag-and-drop landing page builder |

### AI & Advanced Features

| Extension | Description |
|-----------|-------------|
| **ahgNerPlugin** | Named Entity Recognition (Python/spaCy) |
| **ahgSemanticSearchPlugin** | Semantic search, thesaurus, WordNet/Wikidata sync, embeddings |
| **ahgMetadataExtractionPlugin** | EXIF/IPTC/XMP metadata extraction |
| **ahg3DModelPlugin** | 3D model viewer & thumbnails |
| **IiifViewerFramework** | IIIF deep zoom image viewer |
| **ahgRicExplorerPlugin** | Records in Contexts graph viewer |

### API & Integration

| Extension | Description |
|-----------|-------------|
| **ahgAPIPlugin** | Extended REST API endpoints |
| **ahgMigrationPlugin** | Data migration tools |
| **ahgReportBuilderPlugin** | Custom report generation |
| **ahgLoanPlugin** | Object loan management |

### Community Plugins

Plugins by other AtoM community members, tested next to the AHG Extensions. They stay their authors' work and install from the authors' repositories. Results and install notes: [docs/community-plugins.md](docs/community-plugins.md).

| Plugin | Description |
|--------|-------------|
| **[metaIsadSyncPlugin](https://github.com/tatycs/atom-plugins)** (Tatiana Canelhas) | Fills in ISAD(G) fields from an Archivematica AIP after a DIP upload |

---

## 🌍 Compliance Support

### Privacy Regulations

| Jurisdiction | Regulation | Status |
|--------------|------------|--------|
| 🇿🇦 South Africa | POPIA, PAIA, NARSSA | ✅ Full |
| 🇪🇺 European Union | GDPR | ✅ Full |
| 🇺🇸 California | CCPA | ✅ Full |
| 🇨🇦 Canada | PIPEDA | ✅ Full |
| 🇧🇷 Brazil | LGPD | ✅ Full |
| 🇳🇬 Nigeria | NDPA | ✅ Full |
| 🇰🇪 Kenya | DPA | ✅ Full |

### Heritage Accounting Standards

| Standard | Region |
|----------|--------|
| **GRAP 103** | South Africa |
| **IPSAS 17** | International |
| **FRS 102** | United Kingdom |
| **FASAB** | USA Federal |
| **GASB 34** | USA State/Local |
| **AASB 116** | Australia |
| **PSAB/PS 3150** | Canada |
| **NZ PBE IPSAS 17** | New Zealand |
| **mGAAP** | Germany |
| **Custom** | Configurable |

---

## 🔧 CLI Reference
```bash
# Extension Management
php bin/atom extension:discover          # List available
php bin/atom extension:enable <name>     # Enable
php bin/atom extension:disable <name>    # Disable

# Framework
php bin/atom framework:version           # Version
php bin/atom list                        # Every command
```

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| **[INSTALLATION.md](INSTALLATION.md)** | Complete installation guide (7 methods) |
| **[catalog.json](catalog.json)** | Plugin registry manifest (machine-readable) |
| [docs/](docs/) | User guides for each plugin |
| [docs/community-plugins.md](docs/community-plugins.md) | Community plugins tested next to the AHG Extensions |
| [docs/technical/](docs/technical/) | Technical documentation |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

---

## 🏢 About

Developed by **The Archive And Heritage Digital Commons Group**

| | |
|---|---|
| 🌐 Website | [theahg.co.za](https://theahg.co.za) |
| 📧 Email | [info@theahg.co.za](mailto:info@theahg.co.za) |
| 🐙 GitHub | [ArchiveHeritageGroup](https://github.com/ArchiveHeritageGroup) |
| 📦 Releases | [Download](https://github.com/ArchiveHeritageGroup/atom-framework/releases) |

---

## 📄 License

SPDX-License-Identifier: GPL-3.0-or-later

- **Code in this repository** (build and release scripts, landing generator, SharePoint client): GPL-3.0-or-later - see [LICENSE](LICENSE).
- **Documentation** (`docs/`, guides, `.docx` files, `llms.txt`) and the screenshots, images and videos made by The Archive and Heritage Group: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) - see [LICENSE-docs](LICENSE-docs). Third-party material keeps its own licence and is credited where it appears.
- **The AHG plugins and framework** described here: AGPL-3.0-or-later (see their own repositories).
- Third-party dependencies: [THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md). Details: [LICENSING.md](LICENSING.md).

---

<div align="center">

**Made with ❤️ for the archival community**

[![Powered by AtoM](https://img.shields.io/badge/Powered%20by-AtoM-blue.svg)](https://www.accesstomemory.org/)
[![by TAHDCG](https://img.shields.io/badge/by-TAHDCG-green.svg)](https://theahg.co.za)

</div>

## Asking for a new feature

Add a wish to the public wish list: open a new issue in this repository and choose **Feature wish**. The form asks who needs it, the problem, what would solve it, the sector and how much it matters. Wishes carry the `wishlist` label, and the open ones make up the list: https://github.com/ArchiveHeritageGroup/atom-extensions-catalog/issues?q=is%3Aopen+label%3Awishlist

Wishes are reviewed each month. One taken into the [roadmap](docs/reference/ROADMAP.md) is built for the next major release, not the current stable line. For something that is broken, open a normal issue instead. Do not post security weaknesses here.
