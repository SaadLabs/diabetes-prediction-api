
from pydantic import BaseModel, Field
from typing import Literal


class PatientData(BaseModel):
    age: float = Field(ge=18, le=90)
    sex: Literal[0, 1]
    bmi: float = Field(gt=0)
    systolic_bp: float = Field(gt=0)
    diastolic_bp: float = Field(gt=0)
    fasting_glucose: float = Field(gt=0)
    hba1c: float = Field(gt=0)
    fasting_insulin: float = Field(gt=0)
    total_cholesterol: float = Field(gt=0)
    hdl: float = Field(gt=0)
    ldl: float = Field(gt=0)
    triglycerides: float = Field(gt=0)
    smoker: Literal[0, 1]
    physically_active: Literal[0, 1]
    family_history_diabetes: Literal[0, 1]
