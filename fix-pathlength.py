import os

BASE_DIR = "/Users/piyash/.gemini/antigravity/scratch/html-portfolio"
html_files = [os.path.join(BASE_DIR, f) for f in os.listdir(BASE_DIR) if f.endswith('.html') and not f.startswith('test-')]

search_str = '<rect class="card-border-rect" width="100%" height="100%" rx="24" />'
replace_str = '<rect class="card-border-rect" width="100%" height="100%" rx="24" pathLength="1" />'

count = 0
for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if search_str in content:
        updated_content = content.replace(search_str, replace_str)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        print(f"Fixed pathLength attribute in {os.path.basename(file_path)}")
        count += 1

print(f"Total updated: {count}")
