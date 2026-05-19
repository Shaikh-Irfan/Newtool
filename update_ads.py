import os
import glob
import re

html_files = []
for directory in glob.glob('*tools'):
    if os.path.isdir(directory):
        html_files.extend(glob.glob(os.path.join(directory, '*.html')))

ad_html = """  <div class="ad-banner">
    <span class="ad-label">Advertisement</span>
    <div class="ad-placeholder">728 × 90</div>
  </div>"""

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to insert the ad_html right after the drop zone section.
    # The drop zone section typically ends with either:
    # </div>\n  <div id="opts"
    # </div>\n  <div class="options-row" id="opts"
    # <div class="multi-drop-list" id="fileList"></div>\n  <div class="btn-row">
    # Let's find <div id="fileInfo"...>...</div> or <div class="multi-drop-list" id="fileList"></div>
    # and insert after it.
    
    # Using regex to find the end of fileInfo or fileList
    # Pattern 1: <div id="fileInfo" [^>]+>.*?</div> (need to handle nested divs carefully)
    # Actually, simpler: replace `<div id="opts"` with `[AD]\n  <div id="opts"`
    # Or replace `<div class="btn-row">` if `opts` doesn't exist? No, some pages have multiple btn-rows.
    # Best way: Look for `id="fileInfo"` block end, or `id="fileList"` block.
    
    # Let's just insert it before `<div id="opts"` OR if not present, before `<div class="progress-bar"` OR `<div class="btn-row">` that comes right after dz/fileList.
    
    # Let's use a simpler heuristic. We'll look for `<div id="opts"`. If found, insert before it.
    # If not found, look for `<div class="multi-drop-list"` or `<div id="fileInfo"` and insert after their closing tag.
    
    # Let's do it manually via a smart regex or just basic string replacement:
    if '<div id="opts"' in content:
        content = content.replace('<div id="opts"', ad_html + '\n  <div id="opts"')
    elif '<div class="options-row" id="opts"' in content:
        content = content.replace('<div class="options-row" id="opts"', ad_html + '\n  <div class="options-row" id="opts"')
    elif '<div class="multi-drop-list" id="fileList"></div>' in content:
        content = content.replace('<div class="multi-drop-list" id="fileList"></div>', '<div class="multi-drop-list" id="fileList"></div>\n' + ad_html)
    else:
        # try fileInfo end
        # Find <button class="file-remove" ...>✕</button>\n  </div>
        # and insert after it
        content = re.sub(r'(<button class="file-remove"[^>]*>✕</button>\s*</div>)', r'\1\n' + ad_html, content)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated {len(html_files)} files.")
