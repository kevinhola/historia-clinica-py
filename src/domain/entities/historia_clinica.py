"""
Entidad HistoriaClinica - Representa una consulta médica
"""

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import Optional, List
from uuid import UUID, uuid4

from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass
class HistoriaClinica:
    """
    Entidad Historia Clínica.
    Representa una consulta médica individual de un paciente.
    """
    
    # Identificación
    id: UUID = field(default_factory=uuid4)
    patient_id: UUID = field(default_factory=uuid4)
    
    # Información de la consulta
    consultation_date: date = field(default_factory=date.today)
    consultation_type: str = "Consulta general"
    
    # Motivo y enfermedad actual
    reason_for_visit: str = ""  # Motivo de consulta
    current_illness: str = ""   # Enfermedad actual
    
    # Signos vitales
    blood_pressure: Optional[str] = None    # Presión arterial (ej: "120/80")
    heart_rate: Optional[int] = None        # Frecuencia cardíaca (lpm)
    respiratory_rate: Optional[int] = None  # Frecuencia respiratoria (rpm)
    temperature: Optional[float] = None     # Temperatura (°C)
    weight: Optional[float] = None          # Peso (kg)
    height: Optional[float] = None          # Altura (cm)
    oxygen_saturation: Optional[int] = None # Saturación O2 (%)
    
    # Examen físico
    physical_examination: str = ""  # Hallazgos del examen físico
    
    # Diagnóstico
    diagnosis: str = ""           # Diagnóstico principal
    secondary_diagnosis: str = ""  # Diagnósticos secundarios
    
    # Tratamiento
    treatment: str = ""           # Plan de tratamiento
    medications: str = ""         # Medicamentos recetados
    
    # Indicaciones
    indications: str = ""         # Indicaciones generales
    rest_days: Optional[int] = None  # Días de reposo
    
    # Próxima consulta
    follow_up: Optional[str] = None      # Indicaciones de seguimiento
    next_appointment: Optional[date] = None  # Próxima cita
    
    # Notas adicionales
    notes: str = ""               # Notas adicionales
    
    # Metadata
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    created_by: Optional[UUID] = None  # ID del médico
    created_by_name: Optional[str] = None  # Nombre del médico
    
    def __post_init__(self):
        """Validaciones post-inicialización"""
        self.validate()
    
    def validate(self) -> None:
        """Valida la entidad completa"""
        errors = []
        
        # Validar paciente
        if not self.patient_id:
            errors.append("El paciente es obligatorio")
        
        # Validar fecha de consulta
        if self.consultation_date > date.today():
            errors.append("La fecha de consulta no puede ser futura")
        
        # Validar motivo de consulta
        if not self.reason_for_visit or len(self.reason_for_visit.strip()) < 3:
            errors.append("El motivo de consulta es obligatorio")
        
        # Validar signos vitales si se proporcionan
        if self.heart_rate is not None and (self.heart_rate < 30 or self.heart_rate > 250):
            errors.append("Frecuencia cardíaca fuera de rango válido")
        
        if self.temperature is not None and (self.temperature < 30 or self.temperature > 45):
            errors.append("Temperatura fuera de rango válido")
        
        if self.weight is not None and (self.weight < 0.5 or self.weight > 500):
            errors.append("Peso fuera de rango válido")
        
        if self.height is not None and (self.height < 20 or self.height > 300):
            errors.append("Altura fuera de rango válido")
        
        if self.oxygen_saturation is not None and (self.oxygen_saturation < 50 or self.oxygen_saturation > 100):
            errors.append("Saturación de oxígeno fuera de rango válido")
        
        if errors:
            raise ValidationException("Validación de historia clínica fallida", errors)
    
    @property
    def bmi(self) -> Optional[float]:
        """Calcula el IMC (Índice de Masa Corporal)"""
        if self.weight and self.height and self.height > 0:
            height_m = self.height / 100
            return round(self.weight / (height_m ** 2), 2)
        return None
    
    @property
    def bmi_category(self) -> Optional[str]:
        """Retorna categoría del IMC"""
        bmi = self.bmi
        if bmi is None:
            return None
        if bmi < 18.5:
            return "Bajo peso"
        elif bmi < 25:
            return "Peso normal"
        elif bmi < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"
    
    @property
    def has_vital_signs(self) -> bool:
        """Verifica si tiene signos vitales registrados"""
        return any([
            self.blood_pressure,
            self.heart_rate,
            self.temperature,
            self.weight,
            self.height,
            self.oxygen_saturation
        ])
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario"""
        return {
            'id': str(self.id),
            'patient_id': str(self.patient_id),
            'consultation_date': self.consultation_date.isoformat(),
            'consultation_type': self.consultation_type,
            'reason_for_visit': self.reason_for_visit,
            'current_illness': self.current_illness,
            'blood_pressure': self.blood_pressure,
            'heart_rate': self.heart_rate,
            'respiratory_rate': self.respiratory_rate,
            'temperature': self.temperature,
            'weight': self.weight,
            'height': self.height,
            'bmi': self.bmi,
            'bmi_category': self.bmi_category,
            'oxygen_saturation': self.oxygen_saturation,
            'physical_examination': self.physical_examination,
            'diagnosis': self.diagnosis,
            'secondary_diagnosis': self.secondary_diagnosis,
            'treatment': self.treatment,
            'medications': self.medications,
            'indications': self.indications,
            'rest_days': self.rest_days,
            'follow_up': self.follow_up,
            'next_appointment': self.next_appointment.isoformat() if self.next_appointment else None,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'created_by': str(self.created_by) if self.created_by else None,
            'created_by_name': self.created_by_name,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'HistoriaClinica':
        """Crea una entidad desde un diccionario"""
        consultation_date = date.today()
        if data.get('consultation_date'):
            try:
                consultation_date = date.fromisoformat(data['consultation_date'])
            except (ValueError, TypeError):
                pass
        
        next_appointment = None
        if data.get('next_appointment'):
            try:
                next_appointment = date.fromisoformat(data['next_appointment'])
            except (ValueError, TypeError):
                pass
        
        return cls(
            id=UUID(data['id']) if 'id' in data and data['id'] else uuid4(),
            patient_id=UUID(data['patient_id']) if 'patient_id' in data and data['patient_id'] else uuid4(),
            consultation_date=consultation_date,
            consultation_type=data.get('consultation_type', 'Consulta general'),
            reason_for_visit=data.get('reason_for_visit', ''),
            current_illness=data.get('current_illness', ''),
            blood_pressure=data.get('blood_pressure'),
            heart_rate=data.get('heart_rate'),
            respiratory_rate=data.get('respiratory_rate'),
            temperature=data.get('temperature'),
            weight=data.get('weight'),
            height=data.get('height'),
            oxygen_saturation=data.get('oxygen_saturation'),
            physical_examination=data.get('physical_examination', ''),
            diagnosis=data.get('diagnosis', ''),
            secondary_diagnosis=data.get('secondary_diagnosis', ''),
            treatment=data.get('treatment', ''),
            medications=data.get('medications', ''),
            indications=data.get('indications', ''),
            rest_days=data.get('rest_days'),
            follow_up=data.get('follow_up'),
            next_appointment=next_appointment,
            notes=data.get('notes', ''),
            created_by=UUID(data['created_by']) if data.get('created_by') else None,
            created_by_name=data.get('created_by_name'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
        )
    
    @classmethod
    def create(cls, patient_id: UUID, reason_for_visit: str,
               created_by: UUID, created_by_name: str,
               consultation_date: Optional[date] = None,
               **kwargs) -> 'HistoriaClinica':
        """
        Factory method para crear una nueva historia clínica
        
        Args:
            patient_id: ID del paciente
            reason_for_visit: Motivo de consulta
            created_by: ID del médico
            created_by_name: Nombre del médico
            consultation_date: Fecha de consulta
            **kwargs: Campos adicionales
            
        Returns:
            Nueva instancia de HistoriaClinica
        """
        now = datetime.now()
        return cls(
            patient_id=patient_id,
            reason_for_visit=reason_for_visit.strip(),
            created_by=created_by,
            created_by_name=created_by_name,
            consultation_date=consultation_date or date.today(),
            created_at=now,
            updated_at=now,
            **kwargs
        )
