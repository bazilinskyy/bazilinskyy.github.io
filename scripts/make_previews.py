# Preview images shown when a page is shared (LinkedIn, Slack, WhatsApp): images/previews/<page>.jpg,
# 1200x630, with the page title, name and photo in the colours of the dark theme. A page uses its
# image through "image:" in its front matter. To add a page or change a line, edit PAGES and run
# (on a Mac, for the font; needs Pillow):  python3 scripts/make_previews.py
import os

from PIL import Image, ImageDraw, ImageFont

PAGES = {
    'about': ('About', 'Biography, awards and collaborations'),
    'publications': ('Publications', 'Papers, preprints and theses'),
    'talks': ('Talks', 'Invited talks, conferences and chairing'),
    'research': ('Research', 'Automated vehicles and the people around them'),
    'education': ('Education', 'Courses and student supervision'),
    'team': ('Team', 'People and open positions'),
    'cv': ('CV', 'Positions, grants, teaching and service'),
    'volunteering': ('Volunteering', 'Service and organisation of events'),
    'crossing': ('Would you cross?', 'Try a two-minute crossing experiment'),
}
PHOTO = 'images/team/bazilinskyy-mcaa.jpg'
OUT = 'images/previews'
FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
W, H, PHOTO_W, LEFT = 1200, 630, 420, 70
BG, HEADING, TEXT, ACCENT = '#15202B', '#F5F8FA', '#CCD6DD', '#3b94d9'


def font(size, bold=False):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


def fit(draw, text, size, bold=False):
    """The largest font up to size at which text fits left of the photo."""
    while draw.textlength(text, font=font(size, bold)) > W - PHOTO_W - LEFT - 40:
        size -= 2
    return font(size, bold)


def main():
    os.makedirs(OUT, exist_ok=True)
    with Image.open(PHOTO) as im:
        im = im.convert('RGB')
        w = round(im.height * PHOTO_W / H)
        x = (im.width - w) // 2
        photo = im.crop((x, 0, x + w, im.height)).resize((PHOTO_W, H), Image.LANCZOS)
    for name, (title, line) in PAGES.items():
        card = Image.new('RGB', (W, H), BG)
        card.paste(photo, (W - PHOTO_W, 0))
        d = ImageDraw.Draw(card)
        d.rectangle((LEFT, 150, LEFT + 80, 157), fill=ACCENT)
        d.text((LEFT, 270), title, font=fit(d, title, 100, True), fill=HEADING, anchor='ls')
        d.text((LEFT, 335), line, font=fit(d, line, 36), fill=TEXT, anchor='ls')
        d.text((LEFT, 505), 'Dr. Pavlo Bazilinskyy', font=font(38, True), fill=HEADING, anchor='ls')
        d.text((LEFT, 553), 'Assistant professor, TU Eindhoven', font=font(30), fill=TEXT, anchor='ls')
        card.save(f'{OUT}/{name}.jpg', 'JPEG', quality=88, optimize=True, progressive=True)
    print(f'{len(PAGES)} preview images made')


if __name__ == '__main__':
    main()
