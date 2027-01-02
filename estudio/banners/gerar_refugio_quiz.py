"""Banner do Refúgio com o quiz na frente dos louvores (pedido do dono, 02/01/2027). Rodar na raiz do repositório."""
from pathlib import Path
from PIL import Image, ImageDraw
A = Path('estudio/banners')
ns = {}
exec((A/'gerar.py').read_text(encoding='utf-8').split("\nPT,EN=")[0], ns)  # só as funções, sem refazer os outros banners
F, botao, por, X, Y = (ns[k] for k in ('F', 'botao', 'por', 'X', 'Y'))
im = ns['base_refugio'](Image.open(A/'antes/refugio.jpg').convert('RGB'))
d = ImageDraw.Draw(im)
d.text((1280, Y+318), 'Louvores para orar, descansar e sentir a presença de Deus', font=F(44, b'Medium'), fill=(214, 176, 104), anchor='mm')
t = 'QUIZ BÍBLICO TODO DIA ÀS 19H + LOUVORES'; f = F(36, b'Bold'); b = botao('INSCREVA-SE', 62)
m = int(62*.35); bw = b.width-2*m; tw = d.textlength(t, font=f); vao = 36
x = 1280-(tw+vao+bw)/2; print('largura', tw+vao+bw, 'de 1546')
d.text((x, Y+385), t, font=f, fill=(245, 238, 226), anchor='lm')
por(im, b, x+tw+vao+bw/2, Y+385)
im.save(A/'refugio-quiz.jpg', quality=95, subsampling=0)
im.crop((X, Y, X+1546, Y+423)).save('/tmp/crop.png')
