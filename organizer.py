"""
📁 Organizador Automático de Arquivos
--------------------------------------
Organiza automaticamente os arquivos de uma pasta
em subpastas por tipo (PDF, Imagens, Excel, etc.)

Uso:
    python organizer.py                     # Organiza a pasta atual
    python organizer.py /caminho/da/pasta   # Organiza uma pasta específica
"""

import os
import shutil
import sys
from datetime import datetime

# ─── Mapeamento de extensões → nome da pasta de destino ───────────────────────
FILE_CATEGORIES = {
    "Imagens":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos":     [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
    "Audio":      [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "PDFs":       [".pdf"],
    "Excel":      [".xls", ".xlsx", ".csv", ".ods"],
    "Word":       [".doc", ".docx", ".odt", ".rtf"],
    "PowerPoint": [".ppt", ".pptx", ".odp"],
    "Codigo":     [".py", ".js", ".ts", ".html", ".css", ".json", ".xml",
                   ".java", ".c", ".cpp", ".cs", ".go", ".rs", ".php", ".sh"],
    "Compactados":[".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Executaveis":[".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
    "Fontes":     [".ttf", ".otf", ".woff", ".woff2"],
    "Textos":     [".txt", ".md", ".log", ".ini", ".cfg", ".yaml", ".toml"],
}


def get_category(filename: str) -> str:
    """Retorna a categoria de um arquivo com base na extensão."""
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Outros"


def organize_folder(folder_path: str) -> dict:
    """
    Organiza os arquivos da pasta especificada.
    Retorna um resumo com a contagem de arquivos movidos por categoria.
    """
    if not os.path.isdir(folder_path):
        print(f"❌ Erro: '{folder_path}' não é uma pasta válida.")
        sys.exit(1)

    folder_path = os.path.abspath(folder_path)
    print(f"\n📂 Organizando pasta: {folder_path}")
    print("─" * 50)

    summary = {}
    skipped = 0

    # Lista apenas arquivos (ignora subpastas e o próprio script)
    items = [
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
        and f != os.path.basename(__file__)
        and not f.startswith(".")
    ]

    if not items:
        print("⚠️  Nenhum arquivo encontrado para organizar.")
        return summary

    for filename in items:
        source = os.path.join(folder_path, filename)
        category = get_category(filename)

        # Cria a subpasta de destino se não existir
        dest_folder = os.path.join(folder_path, category)
        os.makedirs(dest_folder, exist_ok=True)

        dest = os.path.join(dest_folder, filename)

        # Evita sobrescrever arquivos com o mesmo nome
        if os.path.exists(dest):
            name, ext = os.path.splitext(filename)
            timestamp = datetime.now().strftime("%H%M%S")
            new_name = f"{name}_{timestamp}{ext}"
            dest = os.path.join(dest_folder, new_name)
            print(f"  ⚠️  Renomeado para evitar conflito: {new_name}")

        shutil.move(source, dest)
        summary[category] = summary.get(category, 0) + 1
        print(f"  ✅ {filename}  →  {category}/")

    return summary


def print_summary(summary: dict) -> None:
    """Exibe o resumo final da organização."""
    if not summary:
        return

    total = sum(summary.values())
    print("\n" + "─" * 50)
    print("📊 Resumo da organização:")
    for category, count in sorted(summary.items()):
        bar = "█" * count
        print(f"   {category:<15} {bar} ({count} arquivo{'s' if count > 1 else ''})")
    print(f"\n✨ Total: {total} arquivo{'s' if total > 1 else ''} organizado{'s' if total > 1 else ''}!")


def main():
    # Aceita pasta via argumento ou usa a pasta atual
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    summary = organize_folder(folder)
    print_summary(summary)


if __name__ == "__main__":
    main()
