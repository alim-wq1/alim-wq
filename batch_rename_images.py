import os
import sys
from pathlib import Path

def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    count = 1
    for ext in ['jpg', 'jpeg', 'png']:
        for f in sorted(folder.glob(f'*.{ext}')):
            new_name = folder / f'{count:03d}.{ext}'
            f.rename(new_name)
            count += 1
    print(f'重命名完成，共处理{count-1}张图片')

if __name__ == '__main__':
    main()
