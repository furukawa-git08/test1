import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ========= 設定 =========
excel_file = "S1VW6_K501_FinalTest.xlsx"
sheet_name = "Final_RT"

x_col = "RT後トレイX"
y_col = "RT後トレイY"
ron_col = "F_RT_M19_VDSON_50A"

# ========= データ読み込み =========
df = pd.read_excel(
    excel_file,
    sheet_name=sheet_name,
    engine="openpyxl"
)

# Untest → NaN
df = df.mask(df == "Untest").infer_objects(copy=False)

# 数値化
for c in [x_col, y_col, ron_col]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

df = df[[x_col, y_col, ron_col]].dropna()

# ========= (X,Y)ごとの平均VDSON =========
pivot = df.pivot_table(
    index=y_col,    # 行 = Y
    columns=x_col,  # 列 = X
    values=ron_col,
    aggfunc="mean"
)

# ========= ヒートマップ =========
plt.figure(figsize=(6, 5))

im = plt.imshow(
    pivot.values,
    origin="upper",      # トレイ実配置向き
    aspect="auto",
    cmap="viridis"
)

plt.colorbar(im, label="VDSON @ 50A")

plt.xlabel("Tray X")
plt.ylabel("Tray Y")
plt.title("Tray X/Y Heatmap of VDSON @ 50A")

# 目盛りを実X/Y値に
plt.xticks(
    ticks=np.arange(len(pivot.columns)),
    labels=pivot.columns
)
plt.yticks(
    ticks=np.arange(len(pivot.index)),
    labels=pivot.index
)

plt.tight_layout()
plt.savefig("TrayXY_VDSON_Heatmap.png", dpi=300)
plt.show()