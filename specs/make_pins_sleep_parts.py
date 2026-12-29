"""Pin text helpers shared by the daily pin scripts (from make_pins_sleep.py)."""
F = '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@600&family=Playfair+Display:ital,wght@1,600&family=Montserrat:wght@800&display=swap" rel="stylesheet">'
def label(txt, top, bg, fg, size=72):
    return (f'<div style="position:absolute;top:{top}px;left:0;width:1000px;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};'
            f'font:500 {size}px Lora;line-height:1.15;letter-spacing:-1px;padding:20px 38px 28px">{txt}</div></div>')
def tag(txt, top, bg="#FBF6EE", fg="#2A1F1B"):
    return (f'<div style="position:absolute;top:{top}px;left:0;width:1000px;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};'
            f'font:600 42px \'DM Sans\';padding:16px 32px 20px;border-radius:40px">{txt}</div></div>')
