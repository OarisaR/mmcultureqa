import os
import pandas as pd
from PIL import Image
from IPython.display import display

ROOT = "/kaggle/temp/mmcqa"

def load_data(task="qa", region="bangladesh", track="bn", split="dev", root=ROOT):
    """Return the rows as a table (DataFrame). Defaults to Bangla dev."""
    path = f"{root}/rows/{task}_{region}_{split}_{track}.parquet"
    return pd.read_parquet(path)

def load_image(row, root=ROOT, width=None, height=None):
    """Open the picture that one row points to.
    No width/height  -> original size.
    width and height -> resized to exactly that.
    only one of them -> the other is set to keep the picture's shape.
    """
    img = Image.open(os.path.join(root, row["image"])).convert("RGB")
    w, h = img.size
    if width and not height:
        height = round(h * width / w)
    elif height and not width:
        width = round(w * height / h)
    if width and height:
        img = img.resize((width, height))
    return img

def show_example(df, i, root=ROOT, width=500):
    """Show picture, question and gold answer of row i."""
    row = df.iloc[i]
    display(load_image(row, root, width=width))
    print(row["question"])
    if "answer" in df.columns:
        print("→", row["answer"])
