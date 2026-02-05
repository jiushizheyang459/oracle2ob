import os
import logging
from rules import RULES

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
LOG_DIR = os.path.join(BASE_DIR, "log")
LOG_FILE = os.path.join(LOG_DIR, "convert.log")


def init_dirs():
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(LOG_DIR, exist_ok=True)


def init_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )


def convert_sql(sql: str, filename: str) -> str:
    # 对单个 SQL 内容做规则转换
    for idx, (pattern, repl) in enumerate(RULES, start=1):
        try:
            sql = pattern.sub(repl, sql)
        except Exception as e:
            logging.error(
                f"[RULE-{idx}] 文件 {filename} 转换失败，规则={pattern.pattern}，原因={e}"
            )
            raise
    return sql.strip() + "\n"


def convert_file(src_path: str):
    filename = os.path.basename(src_path)
    dest_path = os.path.join(OUTPUT_DIR, filename)

    try:
        with open(src_path, "r", encoding="utf-8") as f:
            original = f.read()

        converted = convert_sql(original, filename)

        with open(dest_path, "w", encoding="utf-8") as f:
            f.write(converted)

        logging.info(f"[SUCCESS] {filename}")

    except Exception as e:
        logging.error(f"[FAILED] {filename} 转换失败：{e}")


def main():
    init_dirs()
    init_logger()

    sql_files = [
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith(".sql")
    ]

    if not sql_files:
        logging.warning("input 目录下未发现任何 .sql 文件")
        return

    logging.info(f"发现 {len(sql_files)} 个 SQL 文件，开始转换...")

    for file in sql_files:
        convert_file(os.path.join(INPUT_DIR, file))

    logging.info("SQL 转换完成")


if __name__ == "__main__":
    main()
