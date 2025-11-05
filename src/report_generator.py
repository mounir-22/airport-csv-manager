from PIL import Image, ImageDraw, ImageFont
import textwrap
import pandas as pd
import random
import sys
import os

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def get_output_dir():
    """Get a writable directory for output files"""
    # When running from PyInstaller bundle, save in the same folder as the executable
    try:
        if hasattr(sys, '_MEIPASS'):
            # Running from PyInstaller bundle - use directory containing the exe
            return os.path.dirname(sys.executable)
        else:
            # Development mode - use script directory
            return os.path.dirname(os.path.abspath(__file__))
    except:
        return "."


# Config
HEADER_BG_COLOR = (200, 120, 60)   # brown-like header
HEADER_TEXT_COLOR = (255, 255, 255) # white text for headers
VALUE_TEXT_COLOR = (0, 0, 0)
CELL_BORDER_COLOR = (0, 0, 0)
FONT_HEADER = ImageFont.truetype("arialbd.ttf", 18)
FONT_VALUE = ImageFont.truetype("arial.ttf", 16)
PADDING_X = 12
PADDING_Y = 10
LINE_SPACING = 4
MAX_COL_WIDTH = 500

# block definitions (same structure as styled_table copy)
DEFAULT_BLOCKS = [
    {"headers": ["VOLE", "DATE"]},
    {"headers": ["PARKING", "FHP", "RETOUR FHP", "PAMFAIT", "DEBRIEF FAIT", "SUJET DE LAMP"]},
    {"headers": ["CORDO", "LOAD SCH", "MARSHELLER", "CC DMD", "CCCLD", "PEMD", "PELD", "GMMD", "GMLD"]},
    {"headers": ["FINDING"]},
    {"headers": ["COMMENTAIRE"]}
]


def measure_text(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_text_by_width(draw, text, font, max_width):
    if not text:
        return [""]
    words = text.split()
    lines = []
    line = ""
    for w in words:
        test = (line + " " + w).strip()
        w_w, _ = measure_text(draw, test, font)
        if max_width is None or w_w <= max_width:
            line = test
        else:
            if line:
                lines.append(line)
            single_w, _ = measure_text(draw, w, font)
            if max_width is not None and single_w > max_width:
                approx_chars = max(1, int(len(w) * (max_width / single_w)))
                wrapped = textwrap.wrap(w, width=approx_chars)
                for part in wrapped:
                    lines.append(part)
                line = ""
            else:
                line = w
    if line:
        lines.append(line)
    return lines


def generate_random_value():
    options = [
        "Short text", "123", "Long sentence with multiple words to test wrapping functionality.",
        "Another example of a long sentence that should wrap across multiple lines to test height growth.",
        "42", "Random characters: @#$%^&*", "Single word", "Test value",
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
    ]
    return random.choice(options)


def generate_report(user_values=None, ss_index=None, source_file=None, out_image=None):
    """
    Generate a styled report image with multiple blocks.
    
    Args:
        user_values: dict mapping header->value for all headers in DEFAULT_BLOCKS
        ss_index: optional 1-based index into source_file to extract and append as SS block (drops 0 columns)
        source_file: path to source CSV file (defaults to bundled file.csv)
        out_image: output image path (defaults to styled_table_report.png in writable location)
    
    Returns:
        str: path to the saved image file
    """
    # Set default paths if not provided
    if source_file is None:
        source_file = resource_path("file.csv")
    
    if out_image is None:
        output_dir = get_output_dir()
        out_image = os.path.join(output_dir, "styled_table_report.png")
    blocks = [dict(b) for b in DEFAULT_BLOCKS]

    # prepare ss block in-memory if requested
    if ss_index is not None:
        try:
            src_df = pd.read_csv(source_file)
            if ss_index < 1 or ss_index > len(src_df):
                raise IndexError("index out of range")
            sel_row = src_df.iloc[[ss_index - 1]]
            sel_row = sel_row.loc[:, (sel_row != 0).all(axis=0)]
            headers = sel_row.columns.astype(str).tolist()
            values = sel_row.iloc[0].astype(str).tolist()
            blocks.append({"headers": headers, "inputs": values})
        except Exception as e:
            # if failed, ignore ss block
            print("generate_report: failed to create ss block:", e)

    # populate inputs for blocks from user_values or random fallback
    for block in blocks:
        if "inputs" not in block:
            inputs = []
            for h in block["headers"]:
                val = None
                if user_values and h in user_values:
                    val = str(user_values[h])
                if not val or val == "":
                    val = generate_random_value()
                inputs.append(val)
            block["inputs"] = inputs

    # create image measuring object
    tmp_img = Image.new("RGB", (1, 1))
    tmp_draw = ImageDraw.Draw(tmp_img)

    # compute col widths and heights per block
    for block in blocks:
        widths = []
        heights = []
        for i, header in enumerate(block["headers"]):
            value = block["inputs"][i]
            w_h, h_h = measure_text(tmp_draw, header, FONT_HEADER)
            max_width_for_calc = MAX_COL_WIDTH - 2 * PADDING_X if MAX_COL_WIDTH is not None else None
            if max_width_for_calc is None:
                w_v, h_v = measure_text(tmp_draw, value, FONT_VALUE)
                col_w = max(w_h, w_v) + 2 * PADDING_X
                lines = [value] if value else [""]
            else:
                lines = wrap_text_by_width(tmp_draw, value, FONT_VALUE, max_width_for_calc)
                line_widths = [measure_text(tmp_draw, line, FONT_VALUE)[0] for line in lines]
                w_v = max(line_widths) if line_widths else 0
                col_w = max(w_h, w_v) + 2 * PADDING_X
                if col_w > MAX_COL_WIDTH:
                    col_w = MAX_COL_WIDTH
            line_heights = [measure_text(tmp_draw, line, FONT_VALUE)[1] for line in (lines if lines else [""])]
            values_height = sum(line_heights) + LINE_SPACING * (len(line_heights) - 1) + 2 * PADDING_Y
            header_height = h_h + 2 * PADDING_Y
            row_h = max(header_height, values_height)
            widths.append(int(col_w))
            heights.append(int(row_h))
        block["col_widths"] = widths
        block["row_height"] = max(heights)

    img_width = max(sum(b["col_widths"]) for b in blocks) + 2 * PADDING_X
    img_height = sum(b["row_height"] * 2 + 30 for b in blocks) + 2 * PADDING_Y

    img = Image.new("RGB", (img_width, img_height), "white")
    draw = ImageDraw.Draw(img)

    y = PADDING_Y
    for block in blocks:
        x = PADDING_X
        # headers
        for i, header in enumerate(block["headers"]):
            col_w = block["col_widths"][i]
            rect = [x, y, x + col_w, y + block["row_height"]]
            draw.rectangle(rect, outline=CELL_BORDER_COLOR, fill=HEADER_BG_COLOR, width=2)
            w, h = measure_text(draw, header, FONT_HEADER)
            draw.text((x + (col_w - w) / 2, y + (block["row_height"] - h) / 2), header, fill=HEADER_TEXT_COLOR, font=FONT_HEADER)
            x += col_w
        y += block["row_height"]
        # values
        x = PADDING_X
        max_val_height = 0
        for i, value in enumerate(block["inputs"]):
            col_w = block["col_widths"][i]
            rect = [x, y, x + col_w, y + block["row_height"]]
            draw.rectangle(rect, outline=CELL_BORDER_COLOR, fill="white", width=2)
            inner_max = col_w - 2 * PADDING_X
            lines = wrap_text_by_width(draw, value, FONT_VALUE, inner_max if inner_max > 0 else None)
            line_y = y + PADDING_Y
            total_h = 0
            for line in lines:
                w, h = measure_text(draw, line, FONT_VALUE)
                draw.text((x + (col_w - w) / 2, line_y), line, fill=VALUE_TEXT_COLOR, font=FONT_VALUE)
                line_y += h + LINE_SPACING
                total_h += h + LINE_SPACING
            total_h = total_h - LINE_SPACING + 2 * PADDING_Y
            max_val_height = max(max_val_height, total_h)
            x += col_w
        y += int(max_val_height) + 30

    img.save(out_image)
    return out_image


if __name__ == '__main__':
    # quick test
    img = generate_report()
    print('saved', img)
