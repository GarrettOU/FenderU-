# Content Studio shim over SI Head's lib.py: this checkout's cutout path and a static TikTok Sans Bold.
import lib, os
from PIL import ImageFont
lib.C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'src', 'cutout', 'cover-%d.png')
TT = os.environ.get('TT_FONT', 'tt.ttf')   # TikTok Sans Bold, static, saved as build/tt.ttf (not committed)
lib.font = lambda sz, w=700: ImageFont.truetype(TT, sz)
from lib import *
