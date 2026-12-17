set -e
mkdir -p public
curl -fsSL https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/COMMIT/estudio/tonelada/jogo/index.html -o public/index.html
echo 'SHA256  public/index.html' | sha256sum -c
