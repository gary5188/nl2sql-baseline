#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
def get_base_file_path():
    return os.path.dirname(os.path.dirname(__file__))

class Config:
    llm_model = 'qwen3-8b'
    embedding_model = ''
    reranker_model = ''
    base_path = get_base_file_path()
    result_path = os.path.join(base_path,"result")
    data_path = os.path.join(base_path, "data")
    db_sqlite_url =os.path.join(data_path,'data.db')
    questions_path = os.path.join(data_path, "questions.jsonl").replace("\\", "/")
    data_answer_path = os.path.join(result_path,'results.jsonl').replace("\\", "/")

project_config = Config()
