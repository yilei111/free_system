"""代码生成器：根据数据库表自动生成业务模块（model/schema/service/controller）与前端页面。

运行方式（在项目根目录 fastapi-app/ 下执行）：
    python -m app.utils.code_generator
"""

import re
from pathlib import Path

from app.utils.db_info import get_table_info

model_template = """from tortoise.models import Model
from tortoise import fields


class {}(Model):
    id = fields.IntField(pk=True, null=False)
{}
    class Meta:
        table = '{}'
"""


def snake_to_pascal(snake_str: str) -> str:
    """下划线转大驼峰（首字母大写）"""
    components = snake_str.split('_')
    return ''.join(x.title() for x in components)


def snake_to_camel(s: str) -> str:
    """下划线转小驼峰（首字母小写）"""
    parts = s.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])


def covert_sql_tortoise(data_type):
    if data_type == 'int':
        return "IntField"
    elif data_type == 'bigint':
        return "BigIntField"
    elif data_type == 'float' or data_type == 'double':
        return "FloatField"
    elif data_type == 'boolean' or data_type == 'tinyint':
        return "BooleanField"
    elif data_type == 'varchar':
        return "CharField"
    elif data_type == 'datetime' or data_type == 'date' or data_type == 'timestamp':
        return "DateTimeField"


def _app_dir() -> Path:
    """返回 app 包目录（fastapi-app/app）。"""
    return Path(__file__).resolve().parent.parent


# 生成 orm 模型
def write_model_file(database_name: str, table_name: str):
    model_pascal_name = snake_to_pascal(table_name)
    # 查询数据库表信息和字段信息
    table_info = get_table_info(database_name, table_name)
    table_columns = table_info['columns']
    column_str = ""
    for column in table_columns:
        column_name = column['column_name']
        if column_name == "id":
            continue
        column_comment = column['column_comment']
        tortoise_type = covert_sql_tortoise(column['data_type'])
        max_length_str = "max_length=255, " if tortoise_type == 'CharField' else ""
        comment = f"  # {column_comment}" if column_comment else ""
        column_str += f"    {column_name} = fields.{tortoise_type}({max_length_str}null=True){comment}\n"

    module_dir = _app_dir() / "modules" / table_name
    module_dir.mkdir(parents=True, exist_ok=True)

    # model.py
    (module_dir / "model.py").write_text(
        model_template.format(model_pascal_name, column_str, table_name),
        encoding="utf-8",
    )
    # __init__.py（导出模型，供 Tortoise 自动发现）
    (module_dir / "__init__.py").write_text(
        f'"""{table_name} 业务模块。"""\n\n'
        f'from app.modules.{table_name}.model import {model_pascal_name}\n\n'
        f'__all__ = ["{model_pascal_name}"]\n',
        encoding="utf-8",
    )

    print(f"生成模型 <app/modules/{table_name}/model.py> 成功")


# 生成接口（以 employee 模块为模板，复制 schema/service/controller）
def write_api_file(table_name):
    model_pascal_name = snake_to_pascal(table_name)
    template_dir = _app_dir() / "modules" / "employee"
    target_dir = _app_dir() / "modules" / table_name
    target_dir.mkdir(parents=True, exist_ok=True)

    for filename in ("schema.py", "service.py", "controller.py"):
        content = (template_dir / filename).read_text(encoding="utf-8")
        content = content.replace("Employee", model_pascal_name).replace("employee", table_name)
        (target_dir / filename).write_text(content, encoding="utf-8")

    print(f"生成接口 <app/modules/{table_name}/controller.py> 成功")


# 生成vue文件
def copy_vue_file(table_name: str):
    model_pascal_name = snake_to_pascal(table_name)
    model_camel_name = snake_to_camel(table_name)
    project_root = _app_dir().parent
    vue_manager_path = project_root / "vue" / "src" / "views" / "manager"
    src_file = vue_manager_path / "Employee.vue"
    dist_file = vue_manager_path / (model_pascal_name + ".vue")
    # 检查源目录是否存在
    if not src_file.exists():
        raise FileNotFoundError(f"Employee文件不存在: {src_file}")
    # 读取文件内容
    content = src_file.read_text(encoding="utf-8")
    # 替换单词边界上的 "Employee"
    content = re.sub(r'\bEmployee\b', model_pascal_name, content)
    # 替换单词边界上的 "employee"
    content = re.sub(r'\bemployee\b', model_camel_name, content)
    dist_file.write_text(content, encoding="utf-8")
    print(f"{model_pascal_name}.vue生成成功")


if __name__ == "__main__":
    # 修改下方的数据库和表
    database = "student_system"
    table = "clazz"

    write_model_file(database, table)
    write_api_file(table)
    copy_vue_file(table)
