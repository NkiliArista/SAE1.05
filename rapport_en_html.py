from trier import lire_dump  # ta fonction existante

def export_html(chemin_dump, chemin_html):
    data = lire_dump(chemin_dump)

    with open(chemin_html, "w", encoding="utf-8") as f:
        f.write(f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="utf-8">
    <title>Analyse du trafic réseau</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        :root {{
            --bg: #f5f5f7;
            --card-bg: #ffffff;
            --border: #d0d0d5;
            --text-main: #222222;
            --text-muted: #666666;
            --accent: #3b82f6;
            --accent-soft: #e5efff;
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 24px;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
        }}

        .page {{
            max-width: 1100px;
            margin: 0 auto;
        }}

        .card {{
            background-color: var(--card-bg);
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
            padding: 24px 24px 16px;
        }}

        h1 {{
            font-size: 1.6rem;
            margin: 0 0 4px;
        }}

        .subtitle {{
            margin: 0 0 16px;
            color: var(--text-muted);
            font-size: 0.95rem;
        }}

        .meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 16px;
            margin-bottom: 16px;
            padding: 12px 16px;
            border-radius: 10px;
            background-color: var(--accent-soft);
            font-size: 0.9rem;
        }}

        .meta-item strong {{
            font-weight: 600;
        }}

        .table-wrapper {{
            width: 100%;
            overflow-x: auto;
            border-radius: 10px;
            border: 1px solid var(--border);
            background-color: #fff;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            min-width: 600px;
        }}

        thead {{
            background-color: #f9fafb;
        }}

        th, td {{
            padding: 8px 12px;
            text-align: left;
            font-size: 0.85rem;
            border-bottom: 1px solid #edf1f7;
            white-space: nowrap;
        }}

        th {{
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--text-muted);
        }}

        tbody tr:nth-child(even) {{
            background-color: #fafbff;
        }}

        tbody tr:hover {{
            background-color: #eef3ff;
        }}

        code {{
            font-family: "SFMono-Regular", Menlo, Monaco, Consolas, "Liberation Mono", monospace;
            font-size: 0.85rem;
            background-color: #f3f4f6;
            padding: 2px 4px;
            border-radius: 4px;
        }}

        @media (max-width: 700px) {{
            body {{
                padding: 12px;
            }}

            .card {{
                padding: 16px;
            }}

            h1 {{
                font-size: 1.35rem;
            }}

            .meta {{
                flex-direction: column;
                gap: 8px;
            }}
        }}
    </style>
</head>
<body>
<div class="page">
  <div class="card">
    <h1>Analyse du trafic réseau</h1>
    <p class="subtitle">Vue synthétique des paquets extraits.</p>

    <div class="meta">
      <div class="meta-item">
        <strong>Fichier source&nbsp;:</strong>
        <code>{chemin_dump}</code>
      </div>
      <div class="meta-item">
        <strong>Nombre d'entrées&nbsp;:</strong>
        {len(data)}
      </div>
      <div class="meta-item">
        <strong>Affichage&nbsp;:</strong>
        premières 50 lignes
      </div>
    </div>

    <div class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Timestamp</th>
            <th>Source</th>
            <th>Destination</th>
            <th>Protocole</th>
          </tr>
        </thead>
        <tbody>
""")

        for pkt in data[:50]:
            f.write(
                f"          <tr>"
                f"<td>{pkt['timestamp']}</td>"
                f"<td>{pkt['src']}</td>"
                f"<td>{pkt['dst']}</td>"
                f"<td>{pkt['proto']}</td>"
                f"</tr>\n"
            )

        f.write("""        </tbody>
      </table>
    </div>
  </div>
</div>
</body>
</html>
""")

if __name__ == "__main__":
    export_html("DumpFile.txt", "rapport.html")
