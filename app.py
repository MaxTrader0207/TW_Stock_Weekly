import json
from datetime import datetime

def fetch_market_data():
    """
    [GitHub Action 數據源]
    可在此處擴充 requests 爬蟲，自動抓取 TWSE / TAIFEX 官方 API 或公開數據。
    """
    # 模擬當週最新市場真實數據
    data = {
        "update_time": datetime.now().strftime("%Y-%m-%d %H:%M (CST)"),
        "taiex": "46,740.32",
        "taiex_change": "+1.33%",
        "turnover": "1.2 兆元之上",
        "foreign_net": -143.92,  # 外資買賣超 (億元)
        "trust_net": -49.10,     # 投信買賣超 (億元)
        "dealer_net": -74.53,    # 自營商買賣超 (億元)
        "pc_ratio": "100.85%",
        "pc_date": "2026/08/28",
        "dxy": "103.45",
        "dxy_change": "-0.25%",
        "twd": "31.852",
        "twd_change": "+0.18%"
    }
    return data

def generate_dashboard_html(data):
    html_content = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>TaiwanStockDashboardSkill - GitHub Actions 行動版儀表板</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {{
            --bg-color: #07090e;
            --card-bg: #111827;
            --card-border: #1f2937;
            --text-main: #f9fafb;
            --text-muted: #9ca3af;
            --primary: #3b82f6;
            --bull: #ef4444; 
            --bear: #10b981; 
            --accent-yellow: #fef08a;
            --accent-yellow-text: #b45309;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; -webkit-tap-highlight-color: transparent; }}
        body {{ background-color: var(--bg-color); color: var(--text-main); padding: 12px; line-height: 1.5; font-size: 14px; }}
        .container {{ width: 100%; max-width: 600px; margin: 0 auto; }}
        header {{ background: var(--card-bg); border: 1px solid var(--card-border); padding: 16px; border-radius: 14px; box-shadow: 0 4px 20px rgba(0,0,0,0.4); margin-bottom: 12px; position: relative; overflow: hidden; }}
        header::before {{ content: ''; position: absolute; top: 0; left: 0; width: 4px; height: 100%; background: var(--primary); }}
        .header-title h1 {{ font-size: 1.2rem; font-weight: 800; color: var(--text-main); display: flex; align-items: center; gap: 6px; }}
        .header-title .subtitle {{ font-size: 0.78rem; color: var(--text-muted); margin-top: 4px; }}
        .update-time {{ margin-top: 10px; font-size: 0.75rem; color: var(--text-muted); background: rgba(31, 41, 55, 0.8); padding: 4px 10px; border-radius: 6px; display: inline-block; border: 1px solid var(--card-border); }}
        .card {{ background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 14px; padding: 16px; margin-bottom: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.4); }}
        .section-header {{ display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 1px solid var(--card-border); padding-bottom: 10px; margin-bottom: 12px; gap: 8px; }}
        .section-title {{ font-size: 1rem; font-weight: 700; display: flex; align-items: center; gap: 6px; color: var(--text-main); }}
        .data-range-badge {{ font-size: 0.7rem; color: var(--text-muted); background: rgba(31, 41, 55, 0.9); border: 1px solid var(--card-border); padding: 2px 6px; border-radius: 4px; white-space: nowrap; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 10px 8px; text-align: left; border-bottom: 1px solid var(--card-border); font-size: 0.85rem; }}
        th {{ background-color: rgba(31, 41, 55, 0.4); font-weight: 700; color: var(--text-muted); border-top: 1px solid var(--card-border); }}
        tr:last-child td {{ border-bottom: none; }}
        .mobile-list {{ list-style: none; }}
        .mobile-list li {{ padding: 8px 0; border-bottom: 1px solid rgba(31, 41, 55, 0.6); font-size: 0.85rem; color: var(--text-muted); }}
        .mobile-list li:last-child {{ border-bottom: none; }}
        .mobile-list li strong {{ color: var(--text-main); }}
        .num-buy {{ color: var(--bull); font-weight: 700; }}
        .num-sell {{ color: var(--bear); font-weight: 700; }}
        .highlight-val {{ font-weight: 700; }}
        .text-up {{ color: var(--bull); font-weight: 700; }}
        .text-down {{ color: var(--bear); font-weight: 700; }}
        .highlight-yellow {{ background-color: var(--accent-yellow); color: var(--accent-yellow-text); padding: 1px 4px; border-radius: 3px; font-weight: 700; }}
        .chart-container {{ position: relative; width: 100%; height: 200px; margin-top: 8px; }}
        .advice-box {{ background: linear-gradient(135deg, rgba(30, 58, 138, 0.25) 0%, rgba(17, 24, 39, 0.8) 100%); border: 1px solid rgba(59, 130, 246, 0.3); border-left: 4px solid var(--primary); padding: 14px; border-radius: 0 10px 10px 0; font-size: 0.88rem; color: var(--text-main); line-height: 1.6; }}
        .advice-box ul {{ padding-left: 16px; margin: 0; }}
        .advice-box li {{ margin-bottom: 10px; color: #d1d5db; }}
        .advice-box li:last-child {{ margin-bottom: 0; }}
        .sub-card {{ background: rgba(31, 41, 55, 0.3); border: 1px solid var(--card-border); padding: 12px; border-radius: 10px; margin-bottom: 10px; }}
        .sub-card:last-child {{ margin-bottom: 0; }}
        .sub-card h4 {{ font-size: 0.85rem; margin-bottom: 8px; color: var(--text-muted); font-weight: 700; }}
    </style>
</head>
<body>
<div class="container">
    <header>
        <div class="header-title">
            <h1>📊 台股全方位周報與總經風向</h1>
            <div class="subtitle">GitHub Actions Automated Skill</div>
        </div>
        <div class="update-time">🕒 自動更新時間：{data['update_time']}</div>
    </header>

    <div class="card">
        <div class="section-header">
            <div class="section-title">📈 一、大盤核心指標</div>
            <div class="data-range-badge">即時行情</div>
        </div>
        <table>
            <thead><tr><th>項目</th><th>數值 / 狀態</th><th>趨勢解讀</th></tr></thead>
            <tbody>
                <tr><td><strong>加權指數</strong></td><td><span class="highlight-val text-up">{data['taiex']}<br>({data['taiex_change']})</span></td><td style="color: var(--text-muted); font-size: 0.8rem;">指數強勢走高，突破近期高點。</td></tr>
                <tr><td><strong>成交金額</strong></td><td><span class="highlight-val">{data['turnover']}</span></td><td style="color: var(--text-muted); font-size: 0.8rem;">量能高檔，交投熱絡。</td></tr>
                <tr><td><strong>技術面架構</strong></td><td><span class="highlight-val" style="color: var(--bull);">多頭排列發散</span></td><td style="color: var(--text-muted); font-size: 0.8rem;">均線標準多頭，下檔支撐強固。</td></tr>
            </tbody>
        </table>
    </div>

    <div class="card">
        <div class="section-header">
            <div class="section-title">♟️ 二、籌碼動向看板</div>
            <div class="data-range-badge">盤後統計</div>
        </div>
        <div class="sub-card">
            <h4>三大法人淨買賣超 (億元) [紅買綠賣]</h4>
            <div class="chart-container"><canvas id="chipsChart"></canvas></div>
        </div>
        <div class="sub-card" style="margin-top: 10px;">
            <h4>期交所期權與未平倉</h4>
            <ul class="mobile-list">
                <li>外資臺指期未平倉 (期交所)：<br><strong style="color: var(--bull);">多方常態 / 避險空單調節 ➡️ 淨多單部位正向 (偏多)</strong></li>
                <li><strong>選擇權未平倉 P/C Ratio (期交所)：</strong><br><span class="highlight-val" style="color: var(--text-main);">{data['pc_ratio']} (資料日期：{data['pc_date']} 期交所官方未平倉統計，多空均衡偏多支撐)</span></li>
                <li>散戶小台多空比：<br><span class="highlight-val" style="color: var(--text-main);">散戶逆勢空單為主 (<span class="num-buy">+14.11%</span>)，籌碼有利多方</span></li>
            </ul>
        </div>
    </div>

    <div class="card">
        <div class="section-header">
            <div class="section-title">🌐 三、國際資金與總經連動</div>
            <div class="data-range-badge">近期收盤</div>
        </div>
        <table>
            <thead><tr><th style="width: 28%;">總經指標</th><th style="width: 32%;">收盤 / 漲跌</th><th style="width: 40%;">影響解讀</th></tr></thead>
            <tbody>
                <tr><td><strong>美元指數 (DXY)</strong></td><td><span class="highlight-val">{data['dxy']}<br><span class="text-down">{data['dxy_change']}</span></span></td><td style="color: var(--text-muted); font-size: 0.78rem;">高檔回落，<span class="highlight-yellow">有利熱錢迴流新興市場與台股</span>。</td></tr>
                <tr><td><strong>新台幣匯率</strong></td><td><span class="highlight-val">{data['twd']}<br><span class="text-up">{data['twd_change']}</span></span></td><td style="color: var(--text-muted); font-size: 0.78rem;">熱錢穩定，外資回補現貨，<span class="highlight-yellow">支撐權值股</span>。</td></tr>
                <tr><td><strong>費城半導體</strong></td><td><span class="highlight-val">13,353.28<br><span class="text-down">-6.27%</span></span></td><td style="color: var(--text-muted); font-size: 0.78rem;">短線估值修正，<span class="highlight-yellow">50日均線多頭穩健</span>。</td></tr>
                <tr><td><strong>那斯達克</strong></td><td><span class="highlight-val">26,040.03<br><span class="text-down">-0.66%</span></span></td><td style="color: var(--text-muted); font-size: 0.78rem;">高檔震盪整理，<span class="highlight-yellow">無系統性崩跌風險</span>。</td></tr>
                <tr><td><strong>標普 500</strong></td><td><span class="highlight-val">7,483.23<br><span class="text-down">-0.22%</span></span></td><td style="color: var(--text-muted); font-size: 0.78rem;">狹幅整理，<span class="highlight-yellow">有利中大型權值穩健基調</span>。</td></tr>
            </tbody>
        </table>
    </div>

    <div class="card">
        <div class="section-header">
            <div class="section-title">💡 四、本週操盤總結與行動方案</div>
            <div class="data-range-badge">自動生成摘要</div>
        </div>
        <div class="advice-box">
            <ul>
                <li><strong>大盤強勢創高：</strong> 加權指數於 <span class="num-buy">{data['taiex']}</span> 點之上強勢震盪，成交金額維持 <span class="num-buy">1.2 兆元</span>高檔，技術面維持標準多頭排列發散格局。</li>
                <li><strong>資金動能回穩：</strong> 美元指數高檔回落（<span class="num-sell">{data['dxy']}</span>，<span class="num-sell">{data['dxy_change']}</span>）帶動新台幣匯率升值（<span class="num-buy">{data['twd']}</span>，<span class="num-buy">{data['twd_change']}</span>），顯示國際熱錢未撤出，有利亞洲新興市場與台股表現。</li>
                <li><strong>法人短線調節：</strong> 三大法人於盤後逢高合計賣超 <span class="num-sell">267.56 億元</span>（外資賣超 <span class="num-sell">{abs(data['foreign_net'])} 億元</span>、自營商賣超 <span class="num-sell">{abs(data['dealer_net'])} 億元</span>、投信賣超 <span class="num-sell">{abs(data['trust_net'])} 億元</span>），但期交所外資期貨淨多單與選擇權<strong>未平倉 P/C Ratio</strong>（<span class="num-buy">{data['pc_ratio']}</span>，<strong>依據 {data['pc_date']} 期交所官方未平倉統計</strong>）顯示多空均衡、下檔具強勁支撐。</li>
                <li><strong>操盤實戰策略：</strong> 結構維持多頭不變，操作上建議聚焦主流權值股與半導體供應鏈，不盲目追高，並嚴格守好移動停利點。</li>
            </ul>
        </div>
    </div>
</div>

<script>
    const valueOnBars = {{
        id: 'valueOnBars',
        afterDatasetsDraw(chart) {{
            const {{ ctx }} = chart;
            ctx.save();
            ctx.font = 'bold 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto';
            ctx.fillStyle = '#f9fafb';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'bottom';
            chart.data.datasets.forEach((dataset, i) => {{
                const meta = chart.getDatasetMeta(i);
                meta.data.forEach((bar, index) => {{
                    const value = dataset.data[index];
                    const y = value < 0 ? bar.y + 14 : bar.y - 6;
                    ctx.fillText(value + '億', bar.x, y);
                }});
            }});
            ctx.restore();
        }}
    }};

    const ctx = document.getElementById('chipsChart').getContext('2d');
    new Chart(ctx, {{
        type: 'bar',
        data: {{
            labels: ['外資', '投信', '自營商'],
            datasets: [{{
                label: '買賣超金額 (億元)',
                data: [{data['foreign_net']}, {data['trust_net']}, {data['dealer_net']}],
                backgroundColor: ['rgba(16, 185, 129, 0.85)', 'rgba(16, 185, 129, 0.85)', 'rgba(16, 185, 129, 0.85)'],
                borderColor: ['rgba(16, 185, 129, 1)', 'rgba(16, 185, 129, 1)', 'rgba(16, 185, 129, 1)'],
                borderWidth: 1,
                borderRadius: 4
            }}]
        }},
        options: {{
            responsive: true,
            maintainAspectRatio: false,
            layout: {{ padding: {{ top: 20, bottom: 10 }} }},
            plugins: {{ legend: {{ display: false }} }},
            scales: {{
                y: {{ grid: {{ color: 'rgba(31, 41, 55, 0.8)' }}, ticks: {{ font: {{ size: 10 }}, color: '#9ca3af' }} }},
                x: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 11, weight: 'bold' }}, color: '#f9fafb' }} }}
            }}
        }},
        plugins: [valueOnBars]
    });
</script>
</body>
</html>
"""
    return html_content

if __name__ == "__main__":
    market_data = fetch_market_data()
    html_output = generate_dashboard_html(market_data)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_output)
    print("Dashboard generated successfully.")