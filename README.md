# Wow-Wow's Wonder Box

Wow-Wow's Wonder Box, an ASA Media production, is an interactive early childhood learning platform for ages 2–5, featuring animated characters, original music, storytelling, and engaging activities that build foundational skills in literacy, mathematics, creativity, social development, and kindergarten readiness.

**Character credit: Arrion S. Abernathy · ASA Media.**

![The Wow Wow’s Wonderland cast gathers in a colorful town square.](artwork/town-square/full-cast.png)

## Meet the neighborhood

Start on the carpet with Miss Wow. Help her choose a classroom helper, sing along with the alphabet parade, then ride home with Tanya Turtle to spot things that begin with T.

| Explore | What’s inside |
| --- | --- |
| [Meet the cast](characters/README.md) | A page-by-page guide to the alphabet characters, community helpers and color representatives |
| [Town square gallery](artwork/README.md) | Two group portraits, four character reference files and the Main Street background |
| [January lessons](curriculum/january.md) | Carpet time, learning goals, activities, singing and Bible Time with Miss Wow |
| [Songs and chants](music/README.md) | The opening theme excerpt, Arthur Apple’s vowel activity and episode music cues |

## Season one

| Episode | Story | Join in |
| --- | --- | --- |
| [01 · Welcome to Our Neighborhood!](episodes/S01E01.md) | Auntie Alpaca introduces the class and its neighbors. | Echo a name and match a sound to a helper. |
| [02 · Tanya Turtle’s Terrific T Dinner](episodes/S01E02.md) | Tanya and Tina hunt for T words on the way home to a family dinner with Tim. | Find **T** and **t**, count one object and name a T food. |

The episode files are working outlines with the available dialogue and song excerpts. Early material uses the working title *Wow Wow WonderTown*.

## Illustrated guides

- [Meet the Alphabet Characters](characters/meet-the-alphabet-characters.pdf) · 13 pages
- [Characters, earlier edition](characters/archive/characters.pdf) · 8 pages

The PDFs above are compact reading copies. The [source archive](characters/source/README.md) includes the full original files in numbered parts and a checked restoration script.


## Character assets
The supplied cast guide contains 52 named characters and one group illustration. The 53 web-ready images are in `public/assets/characters/`, arranged by cast category. `public/characters.json` is the machine-readable catalog with source page, names, dimensions, descriptions, credit, paths and SHA-256 hashes. The original PDF remains the source reference; this repository contains web derivatives, not editable production masters. The alphabet roster supplied does not include D. The source heading “Rubie Red” is preserved despite “Ruby” in its description.

## Cloudflare Pages
Connect this repository, select branch `main`, framework preset **None**, no build command, and build output directory `public`. The static gallery loads WebP images lazily and uses content-fingerprinted URLs. The `_headers` file specifies long-lived immutable caching only for fingerprinted images and revalidation for the catalog and home page. No database, paid image transformation service, or build dependencies are needed.

The existing repository slug stays unchanged to preserve integrations. This is a deployment-ready asset catalog; a Cloudflare deployment must be configured separately.
