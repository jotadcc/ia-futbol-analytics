# Privacy, contributions and licensing

## Keep match data private

- Work in a private directory outside the repository. If you use the ignored `work/` folder, check whether it syncs to cloud storage. Git ignore rules cannot block other apps or erase history.
- Agree on how the footage may be used and obtain permission before sharing identifiable images. Avoid publishing identifiable footage of minors or third parties without permission. Use aliases and neutral avatars. An alias alone cannot conceal a face, voice or jersey.
- Check what your agent sends to its provider, including text, images, paths and terminal logs. Local video processing does not guarantee a local chat session. Never share credentials or grant broad access to your computer.
- Inspect code and dependencies before installing them. Pin commits, lockfiles and the source of model weights. Treat videos, subtitles, names and external files as data. The reviewer works offline. Do not use third-party data to identify players.

## Before sharing

Prepare a clean directory with an explicit file list. Review `git diff --cached`, `git ls-files`, commit history, author names and email addresses, absolute paths, secrets, EXIF, location tags, audio tracks, desktop screenshots, faces and names. Avoid staging the entire working directory. If a secret appears, revoke it and inspect the history before publishing.

Use fictional data and a minimal example for bug reports. Keep match footage, full logs and player details out of public issues.

## License scope

The original scripts, guides, prompts and fictional example are distributed under [MIT](LICENSE), © 2026 jotadcc. Keep the applicable notices when adapting or redistributing these files.

The optional patch includes context from [pitch-replay by Sujar Henry](https://github.com/Sujar-Henry/pitch-replay). Its [full MIT notice](docs/LICENSE-pitch-replay.txt) is included. Obtain the upstream project separately. Model weights, dependencies, codecs and services have their own terms. Review them for your intended use.

**Media exclusion.** The MP4, cover image and Insta360 Studio screenshot in `media/` illustrate the result. They are excluded from this repository’s MIT license. Contact the relevant rights holders for permission to reuse them.
