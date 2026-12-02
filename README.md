# Yaxing Lyu · Research field notes

Chinese and English editions of Yaxing Lyu’s academic homepage, published with GitHub Pages from the root of main.

Edit the bilingual biography in `src/build.py` and the publication records in `src/papers.json`. Run `python3 src/build.py` and commit both generated HTML files. Each edition embeds its portrait, terrain illustration, font, styles and scripts. Keep both editions together for the language switch.

For local text edits, open an HTML file or add `?edit` to the published URL. Press E to edit, Escape to finish, then use the editor’s HTML export to save a copy. Browser edits are local to that browser. Publishing changes requires committing the updated source or exported HTML.

The portrait is the image served on alphaXiv from [the author’s Google Scholar photo](https://scholar.googleusercontent.com/citations?view_op=view_photo&user=wUzKxvsAAAAJ&citpid=2). Paper metadata comes from the linked arXiv and CogSci records, with ECCV venues checked against [DBLP](https://dblp.org/pid/419/8707). The terrain is an original abstract illustration.

Homepage workflow and HTML editing runtime by powerycy, [personal-homepage-skill](https://github.com/shengjidaguai-china/personal-homepage-skill), revision `4e75c5a0b69ce9d797691a040ea9fb7c8f9db4ac`. The runtime license is in `src/vendor/LICENSE.txt`. Instrument Serif and the Noto Sans SC subset are distributed under the SIL Open Font License. Both license files are in `assets/`.
