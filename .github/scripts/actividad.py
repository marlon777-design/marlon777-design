import json, os, urllib.request

def semanas():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}'
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": {"u": os.environ["USUARIO"]}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    c = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [sum(d["contributionCount"] for d in w["contributionDays"]) for w in c["weeks"]], c["totalContributions"]

def dibujar(v, total):
    top = max(v + [1])
    paso = 816 / len(v)
    barras = "".join(
        f"<rect x='{22+i*paso:.1f}' y='{190-max(3,n/top*120):.1f}' width='{paso-4:.1f}' height='{max(3,n/top*120):.1f}' fill='{'#F52846' if n else '#30363D'}'/>"
        for i, n in enumerate(v))
    t = "font-family='ui-monospace,Consolas,Menlo,monospace'"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='862' height='222' viewBox='0 0 862 222'>"
            f"<path d='M13 1H849v6h6v6h6V209h-6v6h-6v6H13v-6h-6v-6h-6V13h6v-6h6z' fill='#0E1117' stroke='#30363D' stroke-width='2'/>"
            f"<text x='22' y='36' fill='#E4E8F0' font-size='16' {t}>{total} contribuciones en el último año</text>"
            f"{barras}<text x='22' y='210' fill='#7D8799' font-size='12' {t}>hace un año</text>"
            f"<text x='838' y='210' fill='#7D8799' font-size='12' text-anchor='end' {t}>hoy</text></svg>")

if __name__ == "__main__":
    os.makedirs("dist", exist_ok=True)
    open("dist/actividad.svg", "w", encoding="utf-8").write(dibujar(*semanas()))
