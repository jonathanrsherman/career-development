STORAGE SEARCH INDEX

Searchable metadata snapshot imported from Documents/Drive Map 2026-10-10,
the existing Claude Code inventories. Source exports remain unchanged.

Search:
  python3 ~/Documents/Codex/storage-index/search.py 'resume'
  python3 ~/Documents/Codex/storage-index/search.py 'contract' --source dropbox
  python3 ~/Documents/Codex/storage-index/search.py '.pdf' --substring --limit 100
  python3 ~/Documents/Codex/storage-index/search.py --stats

Refresh live from the terminal (only reachable sources are replaced;
others keep their previous rows):
  python3 ~/Documents/Codex/storage-index/crawl.py --list
  python3 ~/Documents/Codex/storage-index/crawl.py
  python3 ~/Documents/Codex/storage-index/crawl.py icloud github
Dropbox/Google Drive need the desktop app synced under ~/Library/CloudStorage
or rclone remotes named 'dropbox' and 'gdrive'.

Rebuild after updating the source TSV exports:
  python3 ~/Documents/Codex/storage-index/build.py

This indexes names, paths, sizes, dates and supplied URLs. It does not index
document contents, download cloud files, or continuously sync changes.
coverage.json records input hashes, exact counts and original coverage notes.

Coverage limits inherited from the source:
- Dropbox is partial: the prior crawl stopped inside an old iPhoto library;
  multiple large photo/music/backup folders remain uncrawled.
- Google Drive owned-file inventory is reported complete by the source;
  shared files are partial and some parent paths are unresolved.
- iCloud Drive is reported complete; OneDrive covers the locally synced view.
- Local inventory excludes Library, hidden files, applications and dependencies.
- GitHub covers the eight previously listed personal-account repositories;
  this does not establish coverage of other accounts or organizations.

The original README counts some embedded filename line breaks as files.
The importer preserves those line breaks and counts actual records instead.
Source completeness has not been independently recrawled or verified.
