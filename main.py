import markdown
import argparse
import os

def convert_markdown_to_html(input_file, output_file=None):
    """
    将 Markdown 文件转换为 HTML 文件。
    """
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        return

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()

        html = markdown.markdown(text, extensions=['extra', 'codehilite', 'toc'])

        # 添加简单的 CSS 样式
        style = """
        <style>
            body { font-family: sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 20px; }
            pre { background: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }
            code { font-family: monospace; }
        </style>
        """
        full_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'>{style}</head><body>{html}</body></html>"

        if not output_file:
            output_file = os.path.splitext(input_file)[0] + '.html'

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(full_html)

        print(f"Successfully converted '{input_file}' to '{output_file}'")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    parser = argparse.ArgumentParser(description="A simple Markdown to HTML converter.")
    parser.add_argument("input", help="Input Markdown file path")
    parser.add_argument("-o", "--output", help="Output HTML file path (optional)")

    args = parser.parse_args()
    convert_markdown_to_html(args.input, args.output)

if __name__ == "__main__":
    main()
