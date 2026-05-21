# 📁 Organizador Automático de Arquivos

Um script Python simples que organiza automaticamente os arquivos de uma pasta em subpastas categorizadas por tipo — sem precisar instalar nenhuma biblioteca externa.

## 🚀 Como funciona

O script varre a pasta indicada e move cada arquivo para uma subpasta de acordo com sua extensão:

| Categoria     | Extensões                                      |
|---------------|------------------------------------------------|
| Imagens       | `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg`...     |
| PDFs          | `.pdf`                                         |
| Excel         | `.xls`, `.xlsx`, `.csv`                        |
| Word          | `.doc`, `.docx`, `.rtf`                        |
| PowerPoint    | `.ppt`, `.pptx`                                |
| Videos        | `.mp4`, `.avi`, `.mkv`...                      |
| Audio         | `.mp3`, `.wav`, `.flac`...                     |
| Codigo        | `.py`, `.js`, `.html`, `.json`...              |
| Compactados   | `.zip`, `.rar`, `.7z`...                       |
| Textos        | `.txt`, `.md`, `.log`...                       |
| Outros        | Tudo que não se encaixa acima                  |

## 📦 Requisitos

- Python 3.6+
- Nenhuma biblioteca externa necessária (usa apenas a biblioteca padrão)

## ▶️ Como usar

### Organizar a pasta atual
```bash
python organizer.py
```

### Organizar uma pasta específica
```bash
python organizer.py /caminho/da/pasta
python organizer.py C:\Users\SeuNome\Downloads   # Windows
python organizer.py ~/Downloads                  # Mac / Linux
```

## 🖥️ Exemplo de saída

```
📂 Organizando pasta: /home/usuario/Downloads
──────────────────────────────────────────────────
  ✅ relatorio.pdf         →  PDFs/
  ✅ foto_viagem.jpg       →  Imagens/
  ✅ planilha.xlsx         →  Excel/
  ✅ script.py             →  Codigo/
  ✅ musica.mp3            →  Audio/

──────────────────────────────────────────────────
📊 Resumo da organização:
   Audio           █ (1 arquivo)
   Codigo          █ (1 arquivo)
   Excel           █ (1 arquivo)
   Imagens         █ (1 arquivo)
   PDFs            █ (1 arquivo)

✨ Total: 5 arquivos organizados!
```

## 🛡️ Segurança

- O script **nunca apaga** arquivos — apenas os move
- Se já existir um arquivo com o mesmo nome na pasta de destino, o script **renomeia automaticamente** o arquivo antes de mover, evitando sobrescritas
- Arquivos ocultos (iniciados com `.`) são ignorados

## 🗂️ Estrutura do projeto

```
organizador-de-arquivos/
├── organizer.py   # Script principal
└── README.md      # Documentação
```

## 💡 Possíveis melhorias futuras

- [ ] Modo `--dry-run` para simular sem mover arquivos
- [ ] Organização por data de criação
- [ ] Suporte a subpastas recursivas
- [ ] Interface gráfica com `tkinter`
- [ ] Log em arquivo `.txt` com histórico

## 📄 Licença

MIT — fique à vontade para usar, modificar e distribuir.