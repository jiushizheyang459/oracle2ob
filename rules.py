import re

RULES = [

    # 删除 SQL*Plus 的 prompt
    (re.compile(r"^prompt.*$", re.IGNORECASE | re.MULTILINE), ""),

    # 删除单独一行的 /
    (re.compile(r"^\s*/\s*$", re.MULTILINE), ""),

    # VARCHAR → VARCHAR2
    (re.compile(r"\bVARCHAR\s*\(", re.IGNORECASE), "VARCHAR2("),

    # 隐式时间字符串 → TO_DATE
    (
        re.compile(
            r"'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})'"
        ),
        r"TO_DATE('\1','YYYY-MM-DD HH24:MI:SS')"
    ),

    # SYSDATE 显式化（可选，但推荐）
    (re.compile(r"\bSYSDATE\b", re.IGNORECASE), "SYSDATE"),

    # LISTAGG 结果强制 CAST
    (
        re.compile(
            r"LISTAGG\((.+?)\)\s*WITHIN\s+GROUP\s*\((.+?)\)",
            re.IGNORECASE | re.DOTALL
        ),
        r"CAST(LISTAGG(\1) WITHIN GROUP (\2) AS VARCHAR2(4000))"
    ),

    # CLOB 赋值 → TO_CLOB
    (
        re.compile(
            r"(\w+\s*:=\s*)'([\s\S]*?)';",
            re.IGNORECASE
        ),
        lambda m: f"{m.group(1)}TO_CLOB('{m.group(2)}');"
    ),
]
