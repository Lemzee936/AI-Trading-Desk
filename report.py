from datetime import datetime
from pathlib import Path

def build_report(signals, agents, trades, equity):
    lines = [
        "# Rapport AI Trading Desk",
        f"Généré le : {datetime.now().astimezone().isoformat(timespec='minutes')}",
        "",
        "**MODE SIMULATION UNIQUEMENT — capital fictif.**",
        f"Portefeuille virtuel indicatif : {equity:,.2f} €",
        "",
        "## Marchés analysés",
    ]
    for symbol, s in signals.items():
        lines.append(f"- {symbol}: {s['signal']} — {s.get('reason','')}")
    lines += ["", "## Agents"]
    for a in agents:
        lines.append(f"- {a.name} [{a.status}] : {a.message}")
    lines += ["", f"## Opérations simulées ({len(trades)})"]
    for t in trades[-20:]:
        lines.append(f"- {t.get('date')} — {t.get('symbol')} — {t.get('side')} — frais estimés {t.get('fee_estimate')} €")
    lines += ["", "Les résultats simulés ne garantissent aucun résultat futur."]
    path = Path("data/rapport_quotidien.md")
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
