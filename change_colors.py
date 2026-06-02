import os
import re

files = [r'c:\Users\user1\Desktop\Final Project\frontends\src\App.jsx', r'c:\Users\user1\Desktop\Final Project\App.jsx']

color_map = {
    '#1a3a1a': '#0a192f',
    '#2d6a2d': '#1d4ed8', # Using a more vibrant dark blue
    '#4a9e4a': '#3b82f6', # secondary blue
    '#1a4a2a': '#1e3a8a', # deep blue
    '#2d5a2d': '#1e40af', 
    '#3a5a3a': '#1e3a8a',
    '#4a7c4a': '#2563eb',
    '#f0f4f0': '#f0f4f8',
    '#e8f0e8': '#e2e8f0',
    '#f8fbf8': '#f8fafc',
    '#c8dcc8': '#cbd5e1',
    '#e0ece0': '#e2e8f0',
    '#a8e6a8': '#93c5fd',
    '#f0fff4': '#eff6ff',
    '#e8f5e8': '#dbeafe',
    '#f0fff0': '#eff6ff',
    'rgba(45,106,45,0.08)': 'rgba(29, 78, 216, 0.08)',
    '#27ae60': '#2563eb',
}

for filepath in files:
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        for old_c, new_c in color_map.items():
            content = content.replace(old_c, new_c)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated {filepath}')
    else:
        print(f'File not found: {filepath}')
