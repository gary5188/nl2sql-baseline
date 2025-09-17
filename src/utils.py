#!/usr/bin/env python
# -*- coding: utf-8 -*-
from langchain.prompts import ChatPromptTemplate

# 创建关键提示词
def create_sql_template():
    return ChatPromptTemplate.from_template(
        "你是一个只负责生成 SQLite 语句的助手。你必须严格按照用户的需求，仅输出 SQLite 语句本身，不包含任何解释、注释或多余内容。所有输出都必须是完整的 SQLite 语句\n"
        "请参考例子生成能在以下数据库中执行成功的SQLite代码,不要有多余备注和假设!\n"
        "数据库：{db}\n\n"
        "问题：{q}\n"
        "SQLite语句：\n"
    )

# sql后处理
def process_sql_answer(answer):
    try:
        ind = answer.index("SELECT")
        answer = answer[ind:]
        ind = answer.index(';')
        answer = answer[:ind + 1]
    except ValueError:
        pass

    # 去除引号
    if answer[0] in ['"', "'"]:
        answer = answer[1:]
    if answer[-1] == '"':
        answer = answer[:-1]
    if answer[-1] != ';':
        answer += ';'
    if answer.startswith("```"):
        answer = answer.replace("```", "")

    return answer
