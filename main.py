import os
import shutil

bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(os.path.abspath(__file__))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(bot_dir, "image.png"), os.path.join(out_dir, "entry.png"))
print("wrote entry.png (snowman coffee queue)")
