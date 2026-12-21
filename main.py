"""Copy the snowman coffee-queue picture to the output entry."""
import os as _os
import shutil as _sh

_here = _os.environ.get("MAKEFUN_BOT_DIR") or _os.path.dirname(_os.path.abspath(__file__))
_dest = _os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
_os.makedirs(_dest, exist_ok=True)
_sh.copyfile(_os.path.join(_here, "image.png"), _os.path.join(_dest, "entry.png"))
print("entry.png ready: snowman in the coffee queue")
