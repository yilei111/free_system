"""员工模块 Pydantic 模型（DTO）。"""

from typing import Optional

from pydantic import create_model
from tortoise.contrib.pydantic import pydantic_model_creator

from app.modules.employee.model import Employee

# 基于 ORM 模型生成的只读/响应模型
EmployeeSchema = pydantic_model_creator(Employee)

# 自动生成所有字段为 Optional 的创建/更新模型
EmployeeCreateSchema = create_model(
    "EmployeeCreateSchema",
    **{
        name: (Optional[field.annotation], None)
        for name, field in EmployeeSchema.model_fields.items()
    }
)
