"""
DTOs para Historias Clínicas
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID


@dataclass
class HistoriaCreateDTO:
    """DTO para crear una historia clínica"""
    patient_id: UUID
    consultation_date: date
    consultation_type: str = "Consulta general"
    reason_for_visit: str = ""
    current_illness: str = ""
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    respiratory_rate: Optional[int] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    oxygen_saturation: Optional[int] = None
    physical_examination: str = ""
    diagnosis: str = ""
    secondary_diagnosis: str = ""
    treatment: str = ""
    medications: str = ""
    indications: str = ""
    rest_days: Optional[int] = None
    follow_up: Optional[str] = None
    next_appointment: Optional[date] = None
    notes: str = ""
    
    def validate(self) -> list:
        """Valida el DTO"""
        errors = []
        if not self.patient_id:
            errors.append("Paciente es obligatorio")
        if not self.reason_for_visit or len(self.reason_for_visit) < 3:
            errors.append("Motivo de consulta es obligatorio")
        return errors


@dataclass
class HistoriaUpdateDTO:
    """DTO para actualizar una historia clínica"""
    consultation_type: Optional[str] = None
    reason_for_visit: Optional[str] = None
    current_illness: Optional[str] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    respiratory_rate: Optional[int] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    oxygen_saturation: Optional[int] = None
    physical_examination: Optional[str] = None
    diagnosis: Optional[str] = None
    secondary_diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    medications: Optional[str] = None
    indications: Optional[str] = None
    rest_days: Optional[int] = None
    follow_up: Optional[str] = None
    next_appointment: Optional[date] = None
    notes: Optional[str] = None


@dataclass
class HistoriaResponseDTO:
    """DTO de respuesta para historias clínicas"""
    id: str
    patient_id: str
    consultation_date: str
    consultation_type: str
    reason_for_visit: str
    current_illness: str
    blood_pressure: Optional[str]
    heart_rate: Optional[int]
    respiratory_rate: Optional[int]
    temperature: Optional[float]
    weight: Optional[float]
    height: Optional[float]
    bmi: Optional[float]
    bmi_category: Optional[str]
    oxygen_saturation: Optional[int]
    physical_examination: str
    diagnosis: str
    secondary_diagnosis: str
    treatment: str
    medications: str
    indications: str
    rest_days: Optional[int]
    follow_up: Optional[str]
    next_appointment: Optional[str]
    notes: str
    created_at: Optional[str]
    created_by: Optional[str]
    created_by_name: Optional[str]
    has_vital_signs: bool
    
    @classmethod
    def from_entity(cls, historia) -> 'HistoriaResponseDTO':
        """Crea DTO desde entidad"""
        return cls(
            id=str(historia.id),
            patient_id=str(historia.patient_id),
            consultation_date=historia.consultation_date.isoformat(),
            consultation_type=historia.consultation_type,
            reason_for_visit=historia.reason_for_visit,
            current_illness=historia.current_illness,
            blood_pressure=historia.blood_pressure,
            heart_rate=historia.heart_rate,
            respiratory_rate=historia.respiratory_rate,
            temperature=historia.temperature,
            weight=historia.weight,
            height=historia.height,
            bmi=historia.bmi,
            bmi_category=historia.bmi_category,
            oxygen_saturation=historia.oxygen_saturation,
            physical_examination=historia.physical_examination,
            diagnosis=historia.diagnosis,
            secondary_diagnosis=historia.secondary_diagnosis,
            treatment=historia.treatment,
            medications=historia.medications,
            indications=historia.indications,
            rest_days=historia.rest_days,
            follow_up=historia.follow_up,
            next_appointment=historia.next_appointment.isoformat() if historia.next_appointment else None,
            notes=historia.notes,
            created_at=historia.created_at.isoformat() if historia.created_at else None,
            created_by=str(historia.created_by) if historia.created_by else None,
            created_by_name=historia.created_by_name,
            has_vital_signs=historia.has_vital_signs,
        )
