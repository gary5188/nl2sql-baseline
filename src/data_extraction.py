#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os,sys
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)
import pandas as pd
from utils import *
from langchain.utilities import SQLDatabase
from model.ai_loader import client
from config import project_config
import json

# 获取SQL回答
def get_sql_answer(template, db, question):
    prompt = template.format_messages(q=question, db=db)
    resp = client.chat.completions.create(model=project_config.llm_model, messages=[{"role": "user", "content": prompt[0].content}], temperature=0.7, top_p=0.5,extra_body={"enable_thinking": False} )
    # resp = client.chat.completions.create(model=project_config.model, messages=[{"role": "user", "content": prompt[0].content}], temperature=0.7, top_p=0.5 )
    print(f"问题：{question}")
    print(f"SQL：{resp.choices[0].message.content}",end="\n")
    return resp.choices[0].message.content

def process_data_questions():
    # 获取数据库信息
    db = SQLDatabase.from_uri("sqlite:///"+ project_config.db_sqlite_url, sample_rows_in_table_info=2)
    # 创建提示模板
    sql_template = create_sql_template()
    # 读取问题集
    data = pd.read_json(project_config.questions_path, lines=True,encoding='utf-8')

    # 填充提示模板 -> 生成 sql
    data['sql'] = data.apply(
        lambda row: process_sql_answer(get_sql_answer(sql_template, db, row['question'])),
        axis=1
    )
    # 结果保留问题id 与 sql
    output = data[['id', 'sql']]

    # 写出 JSONL
    with open(project_config.data_answer_path, "w", encoding="utf-8") as f:
        for _, row in output.iterrows():
            record = {
                "id": row["id"],
                "sql": row["sql"]
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


if __name__ == '__main__':
    process_data_questions()
