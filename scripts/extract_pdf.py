#!/usr/bin/env python3
"""
extract_pdf.py — 学术论文 PDF 文本与图片提取工具

用途：对目标 PDF 进行预处理，输出：
  - 一个 {prefix}_text_{timestamp}.txt 文件，包含全部页面的文本
  - 每个页面渲染为 {prefix}_img_{timestamp}_p{N}.png 高清图片（默认 2x 缩放）

依赖：PyMuPDF (fitz)
用法：
  python extract_pdf.py "<PDF路径>" --output-dir "<输出目录>" [--zoom 2] [--prefix ""]
"""

import argparse
import base64
import os
import sys
from datetime import datetime
from pathlib import Path


def extract_pdf(pdf_path: str, output_dir: str, zoom: float = 2.0, prefix: str = ""):
    """
    Extract text and page images from a PDF.

    Args:
        pdf_path: Path to the PDF file.
        output_dir: Directory to write output files.
        zoom: Rendering zoom factor for page images (default 2.0 = 2x).
        prefix: Optional prefix for output filenames.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print("错误：需要安装 PyMuPDF。请运行: pip install PyMuPDF")
        sys.exit(1)

    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        print(f"错误：PDF 文件不存在: {pdf_path}")
        sys.exit(1)

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Build filename prefix
    if not prefix:
        prefix = pdf_path.stem
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_prefix = f"{prefix}_{timestamp}"

    doc = fitz.open(str(pdf_path))
    total_pages = len(doc)

    # --- Extract text ---
    text_path = output_dir / f"{file_prefix}_text.txt"
    all_text_lines = []
    for page_num in range(total_pages):
        page = doc[page_num]
        text = page.get_text("text")
        all_text_lines.append(f"=== 第 {page_num + 1} 页 / Page {page_num + 1} ===\n")
        all_text_lines.append(text if text.strip() else "[此页无可提取文本 / No extractable text on this page]")
        all_text_lines.append("\n\n")

    text_path.write_text("".join(all_text_lines), encoding="utf-8")
    print(f"[文本] {text_path} ({total_pages} 页)")

    # --- Render page images ---
    mat = fitz.Matrix(zoom, zoom)
    img_paths = []
    for page_num in range(total_pages):
        page = doc[page_num]
        pix = page.get_pixmap(matrix=mat)
        img_path = output_dir / f"{file_prefix}_p{page_num + 1:03d}.png"
        pix.save(str(img_path))
        img_paths.append(str(img_path))
        print(f"[图片] {img_path} ({pix.width}x{pix.height})")

    doc.close()

    # --- Summary ---
    print(f"\n完成：共处理 {total_pages} 页")
    print(f"  文本文件: {text_path}")
    print(f"  图片文件: {len(img_paths)} 个")

    return {
        "text_path": str(text_path),
        "img_paths": img_paths,
        "total_pages": total_pages,
    }


def main():
    parser = argparse.ArgumentParser(
        description="学术论文 PDF 文本与图片提取工具 (PyMuPDF)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python extract_pdf.py paper.pdf --output-dir ./output
  python extract_pdf.py paper.pdf --output-dir ./output --zoom 3 --prefix 论文A
        """,
    )
    parser.add_argument("pdf", help="PDF 文件路径")
    parser.add_argument("--output-dir", "-o", default="./output", help="输出目录 (默认: ./output)")
    parser.add_argument("--zoom", "-z", type=float, default=2.0, help="图片缩放倍数 (默认: 2.0)")
    parser.add_argument("--prefix", "-p", default="", help="输出文件前缀 (默认: PDF 文件名)")
    args = parser.parse_args()

    extract_pdf(
        pdf_path=args.pdf,
        output_dir=args.output_dir,
        zoom=args.zoom,
        prefix=args.prefix,
    )


if __name__ == "__main__":
    main()
