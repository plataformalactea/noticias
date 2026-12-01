# Estilo visual A (clásico de empresa). Se aplica al final de la construcción a todas
# las páginas: cambia solo tipografía, colores, esquinas y sombras; no toca textos.
import re, glob, os
D = os.environ['PIL_FUENTE'] + '/Web_Plataforma_Lactea/'
SERIF = 'Newsreader, Georgia, serif'
PAL = {'#F4F7FB':'#FBFAF7','#E6EDF8':'#F1EEE6','#EDF2FA':'#F1EEE6','#DCE6F5':'#ECE8DE','#D4E0F3':'#E6E1D5',
       '#D3DCEA':'#D8D4CA','#CBD8EE':'#D8D4CA','#0E2A4F':'#14233F','#0A1F3D':'#0E1A30','#2B4F9C':'#1E3A74',
       '#213E7D':'#14233F','#3D5793':'#1E3A74','#4D5D78':'#5C6573','#33435F':'#364152','#E8B84A':'#D6B23C',
       '#E4C82B':'#C9A80F','#7A5200':'#7A5F00','#FFF3D6':'#F6EFD9'}
PAL_RE = re.compile('|'.join(PAL), re.I)

def kick(m):
    st = m.group(1)
    for p in (r"letter-spacing:[^;\"]*;?", r"text-transform:\s*uppercase;?", r"font-size:[^;\"]*;?", r"font-weight:[^;\"]*;?", r"font-family:[^;\"]*;?"):
        st = re.sub(p, "", st)
    st = re.sub(r";\s*;", ";", st).strip().rstrip(';')
    return 'style="' + (st + '; ' if st else '') + f'font-family: {SERIF}; font-style: italic; font-size: 18px; font-weight: 400"'

def serif_weight(m):
    t = m.group(0)
    return re.sub(r"font-weight:\s*(800|700)", "font-weight: 500", t) if 'Newsreader' in t else t

def restyle(s):
    s = re.sub(r"font-family:\s*Archivo,\s*sans-serif", f"font-family: {SERIF}", s)
    s = re.sub(r"font-family:\s*Manrope,\s*system-ui,\s*sans-serif", "font-family:'Public Sans',system-ui,sans-serif", s)
    s = re.sub(r'style="[^"]*"', serif_weight, s)
    s = re.sub(r"\{[^{}]*\}", serif_weight, s)
    s = re.sub(r'(<h1[^>]*style="[^"]*?)text-transform:\s*uppercase;?', r'\1', s)
    s = re.sub(r'(<h1[^>]*?)letter-spacing: -0\.01em; ?', r'\1', s)
    s = re.sub(r'style="([^"]*text-transform:\s*uppercase[^"]*)"', kick, s)
    s = PAL_RE.sub(lambda m: PAL[m.group(0).upper()], s)
    s = re.sub(r"border-radius:\s*(\d+(\.\d+)?px)", "border-radius: 0", s)
    s = re.sub(r"box-shadow:[^;\"}]*", "box-shadow:none", s)
    s = s.replace('background: #FFFFFF; border: 1px solid #D8D4CA', 'background: #ECE8DE; border: 1px solid #D8D4CA')
    s = s.replace('background: #F1EEE6; border-radius: 0; padding: 40px', 'background: #ECE8DE; border-radius: 0; padding: 40px')
    s = s.replace('border-radius: 50%; background: #F1EEE6', 'border-radius: 50%; background: #FBFAF7')
    return s

n = 0
for p in glob.glob(D + '*.html') + glob.glob(D + '*/*.html'):
    h = open(p, encoding='utf-8').read(); r = restyle(h)
    if r != h: open(p, 'w', encoding='utf-8').write(r); n += 1
print('estilo A aplicado a', n, 'páginas')
