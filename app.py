"""架空のサンプルデータを検索する最小Streamlitアプリ。"""

from pathlib import Path

import streamlit as st

from data_utils import available_categories, filter_records, load_records


APP_DIR = Path(__file__).resolve().parent
DATA_PATH = APP_DIR / "data" / "sample.csv"


st.set_page_config(page_title="おでかけ候補ファインダー", page_icon="🔎")


@st.cache_data
def get_records() -> list[dict[str, str]]:
    return load_records(DATA_PATH)


st.title("おでかけ候補ファインダー")
st.write("カテゴリやキーワードから、立ち寄り先の候補を探せます。")
st.warning("この画面は、もくもく会用の架空サンプルデータを使用しています。")

try:
    records = get_records()
except (OSError, ValueError) as error:
    st.error(f"データを読み込めませんでした: {error}")
    st.info("DATA.md と data/sample.csv のファイル名・列名を確認してください。")
    st.stop()

categories = ["すべて", *available_categories(records)]

with st.sidebar:
    st.header("絞り込み")
    selected_category = st.selectbox("カテゴリ", categories)
    keyword = st.text_input(
        "キーワード",
        placeholder="名前・エリア・説明から検索",
    )

results = filter_records(records, selected_category, keyword)
st.subheader(f"候補 {len(results)}件")

if not results:
    st.info("条件に合う候補がありません。カテゴリを「すべて」にするか、キーワードを短くしてください。")
else:
    for record in results:
        with st.container(border=True):
            st.markdown(f"### {record['name']}")
            st.caption(f"{record['category']} ・ {record['area']}")
            st.write(record["description"])
            if record["source_url"]:
                st.markdown(f"出所: [{record['source_name']}]({record['source_url']})")
            else:
                st.caption(f"出所: {record['source_name']}")
