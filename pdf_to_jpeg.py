import sys, os, fitz  # PyMuPDF

# pipenv run python pdf_to_jpeg.py ../Tridama-2.pdf ../Tridama-2-images

def pdf_to_jpegs(pdf_path, out_dir="output_images", dpi=200, quality=95, start=None, end=None):
    os.makedirs(out_dir, exist_ok=True)
    doc = fitz.open(pdf_path)

    # page range
    p0 = 0 if start is None else max(0, start - 1)
    p1 = len(doc) if end is None else min(len(doc), end)

    # zoom for desired dpi (72 is 1.0 zoom)
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    for i in range(p0, p1):
        page = doc[i]
        pix = page.get_pixmap(matrix=mat, alpha=False)
        fname = os.path.join(out_dir, f"page_{i+1:04d}.jpg")
        pix.save(fname, jpg_quality=quality)
        print(f"Saved {fname}")

    doc.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:\n  python pdf_to_jpeg.py input.pdf [out_dir] [dpi] [quality] [start_page] [end_page]")
        print("Example:\n  python pdf_to_jpeg.py file.pdf imgs 200 95 1 5")
        sys.exit(1)

    pdf = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "output_images"
    dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    quality = int(sys.argv[4]) if len(sys.argv) > 4 else 95
    start = int(sys.argv[5]) if len(sys.argv) > 5 else None
    end = int(sys.argv[6]) if len(sys.argv) > 6 else None

    pdf_to_jpegs(pdf, out_dir, dpi, quality, start, end)
