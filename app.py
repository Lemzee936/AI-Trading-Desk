import streamlit as st
import pandas as pd
import plotly.express as px
from config import STARTING_BALANCE, MARKETS, MAX_DAILY_LOSS
from market_data import demo_history, make_signal
from agents.team import ResearchAgent, QuantAgent, SkepticAgent, CoachAgent, RiskWall, LeadAgent
from simulator import load_trades, simulate_buy
from report import build_report

st.set_page_config(page_title="AI Trading Desk", page_icon="📈", layout="wide")
st.title("📈 AI Trading Desk")
st.caption("Laboratoire de trading multi-marchés — SIMULATION UNIQUEMENT")

st.warning("Aucun ordre réel n'est envoyé. Les cours affichés en mode démo sont synthétiques, pas des prix de marché.")

symbols = [s for group in MARKETS.values() for s in group]
histories = {s: demo_history(s) for s in symbols}
signals = {s: make_signal(h) for s, h in histories.items()}
trades = load_trades()

c1,c2,c3 = st.columns(3)
c1.metric("Capital virtuel initial", f"{STARTING_BALANCE:,.0f} €")
c2.metric("Marchés suivis", len(symbols))
c3.metric("Opérations simulées", len(trades))

st.subheader("Marchés et signaux pédagogiques")
rows = [{"Marché": k, "Signal": v["signal"], "Prix synthétique": round(v["price"], 2), "RSI": round(v.get("rsi", 0), 1)} for k,v in signals.items()]
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

chosen = st.selectbox("Actif pour examiner l'historique", symbols)
chart = histories[chosen].reset_index(names="date")
st.plotly_chart(px.line(chart, x="date", y="close", title=f"{chosen} — données synthétiques"), use_container_width=True)

st.subheader("Équipe des six agents")
reports = [
    ResearchAgent().run(signals),
    QuantAgent().run(pd.concat(histories.values())),
    SkepticAgent().run(signals),
    CoachAgent().run(trades),
    RiskWall().run(STARTING_BALANCE, 0, STARTING_BALANCE*0.005, MAX_DAILY_LOSS),
]
reports.append(LeadAgent().run(reports))
for r in reports:
    with st.expander(f"{r.name} — {r.status}", expanded=True):
        st.write(r.message)

st.subheader("Simulateur")
st.caption("Les transactions ajoutées ici sont enregistrées comme simulations fictives uniquement.")
if st.button("Simuler un achat pédagogique sur l'actif sélectionné"):
    record = simulate_buy(chosen, signals[chosen]["price"], STARTING_BALANCE)
    st.success(f"Simulation enregistrée : {record['symbol']} — frais estimés {record['fee_estimate']} €")
    st.rerun()

if trades:
    st.subheader("Historique des simulations")
    st.dataframe(pd.DataFrame(trades), use_container_width=True, hide_index=True)
else:
    st.info("Aucune opération simulée pour le moment.")

if st.button("Générer le rapport quotidien"):
    path = build_report(signals, reports, trades, STARTING_BALANCE)
    st.success(f"Rapport créé : {path}")
    st.download_button("Télécharger le rapport", path.read_text(encoding="utf-8"), file_name="rapport_quotidien.md")
