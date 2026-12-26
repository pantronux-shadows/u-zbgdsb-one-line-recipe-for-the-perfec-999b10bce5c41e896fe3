import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    recipe = "Grill shredded sharp cheddar and Gruyère between thick-cut sourdough brushed with mayonnaise over low heat for 4 minutes per side, trapping steam under a lid for the final 30 seconds."
    try:
        os.makedirs('/output', exist_ok=True)
        out_path = '/output/entry.txt'
    except OSError:
        os.makedirs('output', exist_ok=True)
        out_path = 'output/entry.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(recipe)

if __name__ == '__main__':
    main()
