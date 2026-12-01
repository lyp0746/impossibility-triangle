# -*- coding: utf-8 -*-
"""impossibility-triangle 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'impossibility-triangle'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('先读这一页\u3000三条可检验的诊断', 'front_hardcore.html', 'hardcore'),
    ('前言\u3000为什么第四本书关乎“无法统一”', 'front_preface.html', 'preface'),
    ('背景\u3000从三个复杂系统到 C-A-T', 'front_background.html', 'background'),
    ('十分钟读懂本书', 'front_quickstart.html', 'quickstart'),
    ('阅读合约\u3000本书向你承诺什么，又不承诺什么', 'front_theorymap.html', 'theorymap'),
    ('读者指南\u3000按角色选择阅读路径', 'front_roadmap.html', 'roadmap'),
    ('术语、记号与断言分级速查', 'front_terms.html', 'terms'),
]

BACK = [
    ('术语表', 'back_glossary.html', 'apxg'),
    ('结语\u3000从寻求大一统到自觉管理权衡', 'back_epilogue.html', 'epilogue'),
    ('本系列（九本书）', 'back_popular_guide.html', 'popguide'),
    ('附录 A\u3000形式化与证明', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000可证伪登记簿', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000工具与清单', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000失败记录、案例与探针', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000上游、前沿与对话', 'appendix_e.html', 'apxE'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
